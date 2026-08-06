"""TARBIYA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from tarbiya.server.main import app
from tarbiya.server.store import Store, store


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
    assert res.json()["app"] == "TARBIYA"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "suhbat" in meta["activityTypes"]
    assert "tadbir" in meta["activityTypes"]
    assert "qadriyat" in meta["activityTypes"]
    assert "mehnat" in meta["activityTypes"]
    assert "vatanparvarlik" in meta["activityTypes"]
    assert "yuqori" in meta["priorities"]
    assert "yangi" in meta["statuses"]
    assert "rejalashtirilgan" in meta["statuses"]
    assert "otkazilgan" in meta["statuses"]
    assert "baholangan" in meta["statuses"]
    assert "yopilgan" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7ATRBY"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/panel/7ATRBY")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7ATRBY"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(r["status"] != "arxiv" for r in body["entries"])
    assert all("contact" not in r for r in body["entries"])
    assert body["recordsCount"] >= 4
    assert body["scoredCount"] >= 1
    assert body["highPriorityCount"] >= 1
    assert "Halollik haqida suhbat" in [
        r["title"] for r in body["entries"]
    ]
    assert "TB-01/26" in [r["number"] for r in body["entries"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7ATRBY/entries",
        json={
            "title": "Yangi qadriyat suhbati",
            "activityType": "qadriyat",
            "eventDate": "2026-05-10",
            "studentName": "5-V sinf",
            "className": "5-V",
            "direction": "Hurmat",
            "mentorName": "Dilshod Normatov",
            "priority": "oddiy",
            "contact": "+998901112233",
            "note": "Ota-ona ishtirokida ochiq suhbat.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "yangi"
    assert entry["activityTypeLabel"] == "Qadriyat darsi"
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7ATRBY").json()
    assert any(
        r["title"] == "Yangi qadriyat suhbati" for r in pub["entries"]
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
            "name": "12-son maktab tarbiya jurnali",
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
            "number": "TB-21/26",
            "title": "Vatanparvarlik uchrashuvi",
            "activityType": "vatanparvarlik",
            "eventDate": "2026-05-20",
            "studentName": "9-B",
            "className": "9-B",
            "direction": "Vatanparvarlik",
            "mentorName": "Olim Bekmurodov",
            "priority": "yuqori",
            "status": "yangi",
            "contact": "kamola@maktab.uz",
            "note": "Faxriy mehmon bilan uchrashuv rejalashtirildi.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "TB-21/26"
    assert entry_res.json()["entry"]["activityTypeLabel"] == "Vatanparvarlik"
    assert entry_res.json()["entry"]["isHighPriority"] is True
    assert entry_res.json()["entry"]["priority"] == "yuqori"

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "TB-21/26",
            "title": "Boshqa",
            "activityType": "suhbat",
            "eventDate": "2026-06-01",
            "studentName": "Test",
            "className": "8-B",
            "direction": "Test",
            "mentorName": "Test Mentor",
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
            "number": "TB-22/26",
            "title": "Noto‘g‘ri tur",
            "activityType": "sport_klubi",
            "eventDate": "2026-06-01",
            "studentName": "Test",
            "className": "8-B",
            "direction": "Test",
            "mentorName": "Test",
            "priority": "oddiy",
            "contact": "+998901234567",
            "note": "Noto‘g‘ri faoliyat turi.",
        },
    )
    assert bad.status_code == 400

    bad_pri = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "TB-23/26",
            "title": "Noto‘g‘ri ustuvorlik",
            "activityType": "suhbat",
            "eventDate": "2026-06-01",
            "studentName": "Test",
            "className": "8-B",
            "direction": "Test",
            "mentorName": "Test",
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
            "status": "baholangan",
            "action": "Xulosa: tadbir muvaffaqiyatli o‘tdi.",
            "priority": "oddiy",
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "baholangan"
    assert toggled.json()["entry"]["hasAction"] is True
    assert toggled.json()["entry"]["isScored"] is True
    assert toggled.json()["entry"]["priority"] == "oddiy"

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Kamola"
    assert board_view["panels"][0]["recordsCount"] == 1
    assert board_view["panels"][0]["statusCounts"]["baholangan"] == 1
    assert board_view["panels"][0]["scoredCount"] == 1
    assert board_view["panels"][0]["entries"][0]["contact"] == "kamola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["staffName"] == "Kamola"
    assert body["statusCounts"]["baholangan"] == 1
    assert body["entries"][0]["title"] == "Vatanparvarlik uchrashuvi"
    assert "contact" not in body["entries"][0]

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/panel/{panel_code}")
    assert pub3.json()["recordsCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "panelId": "x",
            "title": "Test",
            "activityType": "suhbat",
            "eventDate": "2026-06-01",
            "studentName": "Test",
            "className": "7",
            "direction": "Test",
            "mentorName": "Test",
            "priority": "oddiy",
            "contact": "+998901234567",
            "note": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
