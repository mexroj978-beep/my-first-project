"""VASIYLIK API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from vasiylik.server.main import app
from vasiylik.server.store import Store, store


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
    assert res.json()["app"] == "VASIYLIK"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "vasiy" in meta["caseTypes"]
    assert "homiy" in meta["caseTypes"]
    assert "vaqtincha" in meta["caseTypes"]
    assert "oilaviy" in meta["caseTypes"]
    assert "davlat" in meta["caseTypes"]
    assert "yuqori" in meta["priorities"]
    assert "yangi" in meta["statuses"]
    assert "tekshiruvda" in meta["statuses"]
    assert "tasdiqlangan" in meta["statuses"]
    assert "kuzatuvda" in meta["statuses"]
    assert "yopilgan" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AVASY"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/panel/7AVASY")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AVASY"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(r["status"] != "arxiv" for r in body["entries"])
    assert all("contact" not in r for r in body["entries"])
    assert body["casesCount"] >= 4
    assert body["approvedCount"] >= 1
    assert body["highPriorityCount"] >= 1
    assert "Buvi vasiylik hujjatlari" in [
        r["title"] for r in body["entries"]
    ]
    assert "VS-01/26" in [r["number"] for r in body["entries"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AVASY/entries",
        json={
            "title": "Yangi vaqtincha qaramog‘ arizasi",
            "caseType": "vaqtincha",
            "caseDate": "2026-05-10",
            "studentName": "Dilshod Normatov",
            "className": "7-A",
            "guardianName": "Olim Normatov",
            "relation": "Aka",
            "priority": "oddiy",
            "contact": "+998901112233",
            "note": "Ota ish safari; 2 oyga aka qaramog‘i.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "yangi"
    assert entry["caseTypeLabel"] == "Vaqtincha qaramog‘"
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7AVASY").json()
    assert any(
        r["title"] == "Yangi vaqtincha qaramog‘ arizasi" for r in pub["entries"]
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
            "name": "12-son maktab vasiylik reestri",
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
            "number": "VS-21/26",
            "title": "Homiy ovqatlanish dasturi",
            "caseType": "homiy",
            "caseDate": "2026-05-20",
            "studentName": "Laylo Saidova",
            "className": "8-B",
            "guardianName": "«Nur» jamg‘armasi",
            "relation": "Homiy tashkilot",
            "priority": "yuqori",
            "status": "yangi",
            "contact": "kamola@maktab.uz",
            "note": "Oylik ovqatlanish va kiyim-kechak yordami.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "VS-21/26"
    assert entry_res.json()["entry"]["caseTypeLabel"] == "Homiy"
    assert entry_res.json()["entry"]["isHighPriority"] is True
    assert entry_res.json()["entry"]["priority"] == "yuqori"

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "VS-21/26",
            "title": "Boshqa",
            "caseType": "vasiy",
            "caseDate": "2026-06-01",
            "studentName": "Test",
            "className": "8-B",
            "guardianName": "Test Vasiy",
            "relation": "Buvi",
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
            "number": "VS-22/26",
            "title": "Noto‘g‘ri tur",
            "caseType": "sport_klubi",
            "caseDate": "2026-06-01",
            "studentName": "Test",
            "className": "8-B",
            "guardianName": "Test",
            "relation": "Boshqa",
            "priority": "oddiy",
            "contact": "+998901234567",
            "note": "Noto‘g‘ri ish turi.",
        },
    )
    assert bad.status_code == 400

    bad_pri = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "VS-23/26",
            "title": "Noto‘g‘ri ustuvorlik",
            "caseType": "vasiy",
            "caseDate": "2026-06-01",
            "studentName": "Test",
            "className": "8-B",
            "guardianName": "Test",
            "relation": "Ona",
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
            "action": "Qaror: shartnoma imzolandi.",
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
    assert board_view["panels"][0]["casesCount"] == 1
    assert board_view["panels"][0]["statusCounts"]["tasdiqlangan"] == 1
    assert board_view["panels"][0]["approvedCount"] == 1
    assert board_view["panels"][0]["entries"][0]["contact"] == "kamola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["staffName"] == "Kamola"
    assert body["statusCounts"]["tasdiqlangan"] == 1
    assert body["entries"][0]["title"] == "Homiy ovqatlanish dasturi"
    assert "contact" not in body["entries"][0]

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/panel/{panel_code}")
    assert pub3.json()["casesCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "panelId": "x",
            "title": "Test",
            "caseType": "vasiy",
            "caseDate": "2026-06-01",
            "studentName": "Test",
            "className": "7",
            "guardianName": "Test",
            "relation": "Buvi",
            "priority": "oddiy",
            "contact": "+998901234567",
            "note": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
