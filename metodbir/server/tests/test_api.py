"""METODBIR API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from metodbir.server.main import app
from metodbir.server.store import Store, store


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
    assert res.json()["app"] == "METODBIR"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "navbatdagi" in meta["meetingTypes"]
    assert "ochiq_dars" in meta["meetingTypes"]
    assert "seminar" in meta["meetingTypes"]
    assert "trening" in meta["meetingTypes"]
    assert "tahlil" in meta["meetingTypes"]
    assert "reja_muhokama" in meta["meetingTypes"]
    assert "rejalashtirilgan" in meta["statuses"]
    assert "otkazilgan" in meta["statuses"]
    assert "bayonnoma" in meta["statuses"]
    assert "tasdiqlangan" in meta["statuses"]
    assert "yopilgan" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AMETD"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/panel/7AMETD")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AMETD"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(r["status"] != "arxiv" for r in body["entries"])
    assert all("contact" not in r for r in body["entries"])
    assert body["meetingsCount"] >= 4
    assert body["approvedCount"] >= 1
    assert body["attendeesTotal"] > 0
    assert "Matematika — III chorak ish rejasini tasdiqlash" in [
        r["title"] for r in body["entries"]
    ]
    assert "MB-01/26" in [r["number"] for r in body["entries"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AMETD/entries",
        json={
            "title": "Biologiya — laboratoriya metodikasi seminari",
            "meetingType": "seminar",
            "date": "2026-04-12",
            "chair": "G. Toshmatova",
            "secretary": "Fan rahbari",
            "subjectGroup": "Biologiya",
            "attendees": 10,
            "contact": "+998901112233",
            "note": "Yangi seminar loyihasi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "rejalashtirilgan"
    assert entry["meetingTypeLabel"] == "Seminar"
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7AMETD").json()
    assert any(
        r["title"] == "Biologiya — laboratoriya metodikasi seminari"
        for r in pub["entries"]
    )

    reg = client.post(
        "/api/staff/register",
        json={"name": "Madina", "phone": "+998909998877"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/panels",
        headers=headers,
        json={
            "name": "12-son metodbirlashma",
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
            "number": "MB-21/26",
            "title": "Geografiya — iqlim zonalar ochiq darsi",
            "meetingType": "ochiq_dars",
            "date": "2026-03-15",
            "chair": "B. Saidov",
            "secretary": "Metodist",
            "subjectGroup": "Geografiya",
            "attendees": 15,
            "status": "rejalashtirilgan",
            "contact": "kamola@maktab.uz",
            "note": "Ochiq dars kun tartibi.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "MB-21/26"
    assert entry_res.json()["entry"]["meetingTypeLabel"] == "Ochiq dars"
    assert entry_res.json()["entry"]["hasAttendees"] is True
    assert entry_res.json()["entry"]["attendees"] == 15

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "MB-21/26",
            "title": "Boshqa",
            "meetingType": "seminar",
            "date": "2026-03-20",
            "chair": "Rais",
            "secretary": "Kotib",
            "subjectGroup": "Fan",
            "attendees": 5,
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
            "number": "MB-22/26",
            "title": "Noto‘g‘ri tur",
            "meetingType": "sport_klubi",
            "date": "2026-03-01",
            "chair": "Rais",
            "secretary": "Kotib",
            "subjectGroup": "Fan",
            "attendees": 5,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri yig‘ilish turi.",
        },
    )
    assert bad.status_code == 400

    bad_attendees = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "MB-23/26",
            "title": "Noto‘g‘ri ishtirokchi",
            "meetingType": "navbatdagi",
            "date": "2026-03-01",
            "chair": "Rais",
            "secretary": "Kotib",
            "subjectGroup": "Fan",
            "attendees": 250,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri ishtirokchi oralig‘i.",
        },
    )
    assert bad_attendees.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "tasdiqlangan",
            "action": "Direktor tasdiqladi.",
            "attendees": 16,
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "tasdiqlangan"
    assert toggled.json()["entry"]["hasAction"] is True
    assert toggled.json()["entry"]["isApproved"] is True
    assert toggled.json()["entry"]["attendees"] == 16

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Madina"
    assert board_view["panels"][0]["meetingsCount"] == 1
    assert board_view["panels"][0]["statusCounts"]["tasdiqlangan"] == 1
    assert board_view["panels"][0]["approvedCount"] == 1
    assert board_view["panels"][0]["entries"][0]["contact"] == "kamola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["staffName"] == "Madina"
    assert body["statusCounts"]["tasdiqlangan"] == 1
    assert body["entries"][0]["title"] == "Geografiya — iqlim zonalar ochiq darsi"
    assert "contact" not in body["entries"][0]

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/panel/{panel_code}")
    assert pub3.json()["meetingsCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "panelId": "x",
            "title": "Test",
            "meetingType": "navbatdagi",
            "date": "2026-03-01",
            "chair": "Rais",
            "secretary": "Kotib",
            "subjectGroup": "Fan",
            "attendees": 5,
            "contact": "+998901234567",
            "note": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
