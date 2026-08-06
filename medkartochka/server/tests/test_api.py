"""MEDKARTOCHKA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from medkartochka.server.main import app
from medkartochka.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.staff = fresh.staff
    store.panels = fresh.panels
    store.entries = fresh.entries
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "MEDKARTOCHKA"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "asosiy" in meta["cardTypes"]
    assert "chronik" in meta["cardTypes"]
    assert "allergiya" in meta["cardTypes"]
    assert "emlash" in meta["cardTypes"]
    assert "cheklov" in meta["cardTypes"]
    assert "yuqori" in meta["priorities"]
    assert "yangi" in meta["statuses"]
    assert "tekshiruvda" in meta["statuses"]
    assert "tasdiqlangan" in meta["statuses"]
    assert "kuzatuvda" in meta["statuses"]
    assert "yopilgan" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AMEDK"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/panel/7AMEDK")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AMEDK"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(r["status"] != "arxiv" for r in body["entries"])
    assert all("contact" not in r for r in body["entries"])
    assert body["cardsCount"] >= 4
    assert body["approvedCount"] >= 1
    assert body["highPriorityCount"] >= 1
    assert "Asosiy tibbiy karta" in [
        r["title"] for r in body["entries"]
    ]
    assert "MK-01/26" in [r["number"] for r in body["entries"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AMEDK/entries",
        json={
            "title": "Yangi allergiya yozuvi",
            "cardType": "allergiya",
            "cardDate": "2026-05-10",
            "studentName": "Dilshod Normatov",
            "className": "7-A",
            "diagnosis": "Asalari chaqishi allergiyasi",
            "doctorName": "Dr. Olim Bekmurodov",
            "priority": "oddiy",
            "contact": "+998901112233",
            "note": "Bahorda ochiq maydonda ehtiyot.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "yangi"
    assert entry["cardTypeLabel"] == "Allergiya"
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7AMEDK").json()
    assert any(
        r["title"] == "Yangi allergiya yozuvi" for r in pub["entries"]
    )

    reg = client.post(
        "/api/staff/register",
        json={"name": "Kamola", "phone": "+998909998877"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/panels",
        headers=headers,
        json={
            "name": "12-son maktab tibbiy kartoteka",
            "school": "12-son maktab",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    panel_id = created.json()["panel"]["id"]
    panel_code = created.json()["panel"]["code"]
    assert created.json()["panel"]["term"] == "2025–2026"

    entry_res = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "MK-21/26",
            "title": "Surunkali diabet kuzatuvi",
            "cardType": "chronik",
            "cardDate": "2026-05-20",
            "studentName": "Laylo Saidova",
            "className": "8-B",
            "diagnosis": "1-tip qandli diabet",
            "doctorName": "Dr. Malika Tosheva",
            "priority": "yuqori",
            "status": "yangi",
            "contact": "kamola@maktab.uz",
            "note": "Insulin maktabda saqlanadi; jismoniy yuklama nazorati.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "MK-21/26"
    assert entry_res.json()["entry"]["cardTypeLabel"] == "Surunkali kasallik"
    assert entry_res.json()["entry"]["isHighPriority"] is True
    assert entry_res.json()["entry"]["priority"] == "yuqori"

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "MK-21/26",
            "title": "Boshqa",
            "cardType": "asosiy",
            "cardDate": "2026-06-01",
            "studentName": "Test",
            "className": "8-B",
            "diagnosis": "Test",
            "doctorName": "Test Doctor",
            "priority": "past",
            "contact": "+998901234567",
            "note": "Takroriy raqam tekshiruvi.",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "MK-22/26",
            "title": "Noto‘g‘ri tur",
            "cardType": "sport_klubi",
            "cardDate": "2026-06-01",
            "studentName": "Test",
            "className": "8-B",
            "diagnosis": "Test",
            "doctorName": "Test",
            "priority": "oddiy",
            "contact": "+998901234567",
            "note": "Noto‘g‘ri karta turi.",
        },
    )
    assert bad.status_code == 400

    bad_pri = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "MK-23/26",
            "title": "Noto‘g‘ri ustuvorlik",
            "cardType": "asosiy",
            "cardDate": "2026-06-01",
            "studentName": "Test",
            "className": "8-B",
            "diagnosis": "Test",
            "doctorName": "Test",
            "priority": "super",
            "contact": "+998901234567",
            "note": "Noto‘g‘ri ustuvorlik qiymati.",
        },
    )
    assert bad_pri.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "tasdiqlangan",
            "action": "Qaror: karta tasdiqlandi.",
            "priority": "oddiy",
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "tasdiqlangan"
    assert toggled.json()["entry"]["hasAction"] is True
    assert toggled.json()["entry"]["isApproved"] is True
    assert toggled.json()["entry"]["priority"] == "oddiy"

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Kamola"
    assert board_view["panels"][0]["cardsCount"] == 1
    assert board_view["panels"][0]["statusCounts"]["tasdiqlangan"] == 1
    assert board_view["panels"][0]["approvedCount"] == 1
    assert board_view["panels"][0]["entries"][0]["contact"] == "kamola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["staffName"] == "Kamola"
    assert body["statusCounts"]["tasdiqlangan"] == 1
    assert body["entries"][0]["title"] == "Surunkali diabet kuzatuvi"
    assert "contact" not in body["entries"][0]

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/panel/{panel_code}")
    assert pub3.json()["cardsCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "panelId": "x",
            "title": "Test",
            "cardType": "asosiy",
            "cardDate": "2026-06-01",
            "studentName": "Test",
            "className": "7",
            "diagnosis": "Test",
            "doctorName": "Test",
            "priority": "oddiy",
            "contact": "+998901234567",
            "note": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
