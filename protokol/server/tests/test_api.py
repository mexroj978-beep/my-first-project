"""PROTOKOL API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from protokol.server.main import app
from protokol.server.store import Store, store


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
    assert res.json()["app"] == "PROTOKOL"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "pedagogik_kengash" in meta["meetingTypes"]
    assert "metodbirlashma" in meta["meetingTypes"]
    assert "ota_ona" in meta["meetingTypes"]
    assert "direktorat" in meta["meetingTypes"]
    assert "xavfsizlik" in meta["meetingTypes"]
    assert "sinf_yigilishi" in meta["meetingTypes"]
    assert "loyiha" in meta["statuses"]
    assert "tasdiqlashda" in meta["statuses"]
    assert "tasdiqlangan" in meta["statuses"]
    assert "ijro" in meta["statuses"]
    assert "yopilgan" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7APRKL"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/panel/7APRKL")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7APRKL"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(r["status"] != "arxiv" for r in body["entries"])
    assert all("contact" not in r for r in body["entries"])
    assert body["protocolsCount"] >= 4
    assert body["approvedCount"] >= 1
    assert body["decisionsTotal"] >= 1
    assert "Chorak yakuni — sifat tahlili" in [r["title"] for r in body["entries"]]
    assert "P-01/26" in [r["number"] for r in body["entries"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7APRKL/entries",
        json={
            "title": "Sinf yig‘ilishi — bahorgi reja",
            "meetingType": "sinf_yigilishi",
            "meetingDate": "2026-03-25",
            "chair": "Sinf rahbari",
            "secretary": "O‘quvchi sardori",
            "decisions": 1,
            "contact": "+998901112233",
            "note": "Yangi sinf yig‘ilishi loyihasi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "loyiha"
    assert entry["meetingTypeLabel"] == "Sinf yig‘ilishi"
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7APRKL").json()
    assert any(r["title"] == "Sinf yig‘ilishi — bahorgi reja" for r in pub["entries"])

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
            "name": "12-son protokol",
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
            "number": "P-21/26",
            "title": "Metodbirlashma — ochiq dars",
            "meetingType": "metodbirlashma",
            "meetingDate": "2026-04-01",
            "chair": "Kafedra boshlig‘i",
            "secretary": "Kotib",
            "decisions": 4,
            "status": "loyiha",
            "contact": "kamola@maktab.uz",
            "note": "Ochiq dars rejasi muhokamasi.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "P-21/26"
    assert entry_res.json()["entry"]["meetingTypeLabel"] == "Metodbirlashma"
    assert entry_res.json()["entry"]["hasDecisions"] is True
    assert entry_res.json()["entry"]["decisions"] == 4

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "P-21/26",
            "title": "Boshqa",
            "meetingType": "direktorat",
            "meetingDate": "2026-04-02",
            "chair": "Direktor",
            "secretary": "Kotib",
            "decisions": 1,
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
            "number": "P-22/26",
            "title": "Noto‘g‘ri tur",
            "meetingType": "sport_klubi",
            "meetingDate": "2026-04-03",
            "chair": "Rais",
            "secretary": "Kotib",
            "decisions": 1,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri yig‘ilish turi.",
        },
    )
    assert bad.status_code == 400

    bad_decisions = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "P-23/26",
            "title": "Noto‘g‘ri qaror",
            "meetingType": "pedagogik_kengash",
            "meetingDate": "2026-04-04",
            "chair": "Rais",
            "secretary": "Kotib",
            "decisions": 250,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri qarorlar soni.",
        },
    )
    assert bad_decisions.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "tasdiqlangan",
            "action": "Direktor imzoladi.",
            "decisions": 5,
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "tasdiqlangan"
    assert toggled.json()["entry"]["hasAction"] is True
    assert toggled.json()["entry"]["isApproved"] is True
    assert toggled.json()["entry"]["decisions"] == 5

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Madina"
    assert board_view["panels"][0]["protocolsCount"] == 1
    assert board_view["panels"][0]["statusCounts"]["tasdiqlangan"] == 1
    assert board_view["panels"][0]["approvedCount"] == 1
    assert board_view["panels"][0]["entries"][0]["contact"] == "kamola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["staffName"] == "Madina"
    assert body["statusCounts"]["tasdiqlangan"] == 1
    assert body["entries"][0]["title"] == "Metodbirlashma — ochiq dars"
    assert "contact" not in body["entries"][0]

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/panel/{panel_code}")
    assert pub3.json()["protocolsCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "panelId": "x",
            "title": "Test",
            "meetingType": "pedagogik_kengash",
            "meetingDate": "2026-04-01",
            "chair": "Rais",
            "secretary": "Kotib",
            "decisions": 1,
            "contact": "+998901234567",
            "note": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
