"""TAHLIL API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from tahlil.server.main import app
from tahlil.server.store import Store, store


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
    assert res.json()["app"] == "TAHLIL"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "ochiq_dars" in meta["visitTypes"]
    assert "ozaro_tashrif" in meta["visitTypes"]
    assert "nazorat" in meta["visitTypes"]
    assert "attestat" in meta["visitTypes"]
    assert "demo" in meta["visitTypes"]
    assert "mentorlik" in meta["visitTypes"]
    assert "loyiha" in meta["statuses"]
    assert "baholangan" in meta["statuses"]
    assert "muhokamada" in meta["statuses"]
    assert "tasdiqlangan" in meta["statuses"]
    assert "yopilgan" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7ATAHL"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/panel/7ATAHL")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7ATAHL"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(r["status"] != "arxiv" for r in body["entries"])
    assert all("contact" not in r for r in body["entries"])
    assert body["analysesCount"] >= 4
    assert body["approvedCount"] >= 1
    assert body["averageScore"] > 0
    assert "Algebra — kvadrat tenglamalar" in [r["title"] for r in body["entries"]]
    assert "T-01/26" in [r["number"] for r in body["entries"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7ATAHL/entries",
        json={
            "title": "Biologiya — hujayra tuzilishi",
            "visitType": "ozaro_tashrif",
            "lessonDate": "2026-03-25",
            "teacher": "G. Toshmatova",
            "observer": "Hamkasb",
            "subject": "Biologiya",
            "className": "8-B",
            "score": 70,
            "contact": "+998901112233",
            "note": "Yangi o‘zaro tashrif loyihasi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "loyiha"
    assert entry["visitTypeLabel"] == "O‘zaro tashrif"
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7ATAHL").json()
    assert any(r["title"] == "Biologiya — hujayra tuzilishi" for r in pub["entries"])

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
            "name": "12-son tahlil",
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
            "number": "T-21/26",
            "title": "Geografiya — iqlim zonalar",
            "visitType": "nazorat",
            "lessonDate": "2026-04-01",
            "teacher": "B. Saidov",
            "observer": "Metodist",
            "subject": "Geografiya",
            "className": "7-A",
            "score": 84,
            "status": "loyiha",
            "contact": "kamola@maktab.uz",
            "note": "Nazorat darsi kuzatuvi.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "T-21/26"
    assert entry_res.json()["entry"]["visitTypeLabel"] == "Nazorat"
    assert entry_res.json()["entry"]["hasScore"] is True
    assert entry_res.json()["entry"]["score"] == 84

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "T-21/26",
            "title": "Boshqa",
            "visitType": "demo",
            "lessonDate": "2026-04-02",
            "teacher": "O‘qituvchi",
            "observer": "Kuzatuvchi",
            "subject": "Fan",
            "className": "5-A",
            "score": 50,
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
            "number": "T-22/26",
            "title": "Noto‘g‘ri tur",
            "visitType": "sport_klubi",
            "lessonDate": "2026-04-03",
            "teacher": "O‘qituvchi",
            "observer": "Kuzatuvchi",
            "subject": "Fan",
            "className": "5-A",
            "score": 50,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri kuzatuv turi.",
        },
    )
    assert bad.status_code == 400

    bad_score = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "T-23/26",
            "title": "Noto‘g‘ri baho",
            "visitType": "ochiq_dars",
            "lessonDate": "2026-04-04",
            "teacher": "O‘qituvchi",
            "observer": "Kuzatuvchi",
            "subject": "Fan",
            "className": "5-A",
            "score": 150,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri baho oralig‘i.",
        },
    )
    assert bad_score.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "tasdiqlangan",
            "action": "Direktor tasdiqladi.",
            "score": 90,
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "tasdiqlangan"
    assert toggled.json()["entry"]["hasAction"] is True
    assert toggled.json()["entry"]["isApproved"] is True
    assert toggled.json()["entry"]["score"] == 90

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Madina"
    assert board_view["panels"][0]["analysesCount"] == 1
    assert board_view["panels"][0]["statusCounts"]["tasdiqlangan"] == 1
    assert board_view["panels"][0]["approvedCount"] == 1
    assert board_view["panels"][0]["entries"][0]["contact"] == "kamola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["staffName"] == "Madina"
    assert body["statusCounts"]["tasdiqlangan"] == 1
    assert body["entries"][0]["title"] == "Geografiya — iqlim zonalar"
    assert "contact" not in body["entries"][0]

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/panel/{panel_code}")
    assert pub3.json()["analysesCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "panelId": "x",
            "title": "Test",
            "visitType": "ochiq_dars",
            "lessonDate": "2026-04-01",
            "teacher": "O‘qituvchi",
            "observer": "Kuzatuvchi",
            "subject": "Fan",
            "className": "5-A",
            "score": 50,
            "contact": "+998901234567",
            "note": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
