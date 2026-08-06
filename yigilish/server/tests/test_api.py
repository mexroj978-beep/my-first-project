"""YIGILISH API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from yigilish.server.main import app
from yigilish.server.store import Store, store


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
    assert res.json()["app"] == "YIGILISH"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "sinf" in meta["meetingTypes"]
    assert "umumiy" in meta["meetingTypes"]
    assert "mavzuli" in meta["meetingTypes"]
    assert "favqulodda" in meta["meetingTypes"]
    assert "onlayn" in meta["meetingTypes"]
    assert "yakka" in meta["meetingTypes"]
    assert "rejalashtirilgan" in meta["statuses"]
    assert "elon" in meta["statuses"]
    assert "otkazilgan" in meta["statuses"]
    assert "bayonnoma" in meta["statuses"]
    assert "yopilgan" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AYGLS"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/panel/7AYGLS")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AYGLS"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(r["status"] != "arxiv" for r in body["entries"])
    assert all("contact" not in r for r in body["entries"])
    assert body["meetingsCount"] >= 4
    assert body["protocolCount"] >= 1
    assert body["attendeesTotal"] > 0
    assert "7-A chorak yakuni va uy vazifalari" in [
        r["title"] for r in body["entries"]
    ]
    assert "YG-01/26" in [r["number"] for r in body["entries"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AYGLS/entries",
        json={
            "title": "8-B bahorgi ota-ona suhbatlari",
            "meetingType": "sinf",
            "meetingDate": "2026-05-10",
            "className": "8-B",
            "chair": "G. Toshmatova",
            "attendees": 22,
            "contact": "+998901112233",
            "note": "Davomat va baholar muhokamasi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "rejalashtirilgan"
    assert entry["meetingTypeLabel"] == "Sinf yig‘ilishi"
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7AYGLS").json()
    assert any(
        r["title"] == "8-B bahorgi ota-ona suhbatlari" for r in pub["entries"]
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
            "name": "12-son ota-ona paneli",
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
            "number": "YG-21/26",
            "title": "10-A kasb orientatsiyasi",
            "meetingType": "mavzuli",
            "meetingDate": "2026-05-20",
            "className": "10-A",
            "chair": "B. Saidov",
            "attendees": 30,
            "status": "rejalashtirilgan",
            "contact": "kamola@maktab.uz",
            "note": "Kasb tanlash va oliygohlar.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "YG-21/26"
    assert entry_res.json()["entry"]["meetingTypeLabel"] == "Mavzuli"
    assert entry_res.json()["entry"]["hasAttendees"] is True
    assert entry_res.json()["entry"]["attendees"] == 30

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "YG-21/26",
            "title": "Boshqa",
            "meetingType": "sinf",
            "meetingDate": "2026-06-01",
            "className": "7",
            "chair": "Rais",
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
            "number": "YG-22/26",
            "title": "Noto‘g‘ri tur",
            "meetingType": "sport_klubi",
            "meetingDate": "2026-06-01",
            "className": "7",
            "chair": "Rais",
            "attendees": 5,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri yig‘ilish turi.",
        },
    )
    assert bad.status_code == 400

    bad_att = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "YG-23/26",
            "title": "Noto‘g‘ri ishtirok",
            "meetingType": "sinf",
            "meetingDate": "2026-06-01",
            "className": "7",
            "chair": "Rais",
            "attendees": 250,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri ishtirokchi oralig‘i.",
        },
    )
    assert bad_att.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "bayonnoma",
            "action": "Qaror: kasb kuni tashkil etilsin.",
            "attendees": 32,
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "bayonnoma"
    assert toggled.json()["entry"]["hasAction"] is True
    assert toggled.json()["entry"]["hasProtocol"] is True
    assert toggled.json()["entry"]["attendees"] == 32

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Madina"
    assert board_view["panels"][0]["meetingsCount"] == 1
    assert board_view["panels"][0]["statusCounts"]["bayonnoma"] == 1
    assert board_view["panels"][0]["protocolCount"] == 1
    assert board_view["panels"][0]["entries"][0]["contact"] == "kamola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["staffName"] == "Madina"
    assert body["statusCounts"]["bayonnoma"] == 1
    assert body["entries"][0]["title"] == "10-A kasb orientatsiyasi"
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
            "meetingType": "sinf",
            "meetingDate": "2026-06-01",
            "className": "7",
            "chair": "Rais",
            "attendees": 5,
            "contact": "+998901234567",
            "note": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
