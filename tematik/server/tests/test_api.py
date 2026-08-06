"""TEMATIK API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from tematik.server.main import app
from tematik.server.store import Store, store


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
    assert res.json()["app"] == "TEMATIK"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "chorak" in meta["planTypes"]
    assert "yillik" in meta["planTypes"]
    assert "blok" in meta["planTypes"]
    assert "modul" in meta["planTypes"]
    assert "fan_guruhi" in meta["planTypes"]
    assert "sinf_guruhi" in meta["planTypes"]
    assert "loyiha" in meta["statuses"]
    assert "korib_chiqilmoqda" in meta["statuses"]
    assert "tasdiqlangan" in meta["statuses"]
    assert "amalda" in meta["statuses"]
    assert "yopilgan" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7ATEMT"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/panel/7ATEMT")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7ATEMT"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(r["status"] != "arxiv" for r in body["entries"])
    assert all("contact" not in r for r in body["entries"])
    assert body["plansCount"] >= 4
    assert body["approvedCount"] >= 1
    assert body["hoursTotal"] > 0
    assert "Algebra — kvadrat tenglamalar bloki" in [r["title"] for r in body["entries"]]
    assert "TM-01/26" in [r["number"] for r in body["entries"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7ATEMT/entries",
        json={
            "title": "Biologiya — hujayra tuzilishi moduli",
            "planType": "modul",
            "period": "IV chorak",
            "teacher": "G. Toshmatova",
            "coordinator": "Fan rahbari",
            "subject": "Biologiya",
            "className": "8-B",
            "hours": 14,
            "contact": "+998901112233",
            "note": "Yangi modul loyihasi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "loyiha"
    assert entry["planTypeLabel"] == "Modul"
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7ATEMT").json()
    assert any(r["title"] == "Biologiya — hujayra tuzilishi moduli" for r in pub["entries"])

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
            "name": "12-son tematik",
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
            "number": "TM-21/26",
            "title": "Geografiya — iqlim zonalar",
            "planType": "chorak",
            "period": "III chorak",
            "teacher": "B. Saidov",
            "coordinator": "Metodist",
            "subject": "Geografiya",
            "className": "7-A",
            "hours": 20,
            "status": "loyiha",
            "contact": "kamola@maktab.uz",
            "note": "Choraklik tematik reja.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "TM-21/26"
    assert entry_res.json()["entry"]["planTypeLabel"] == "Choraklik"
    assert entry_res.json()["entry"]["hasHours"] is True
    assert entry_res.json()["entry"]["hours"] == 20

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "TM-21/26",
            "title": "Boshqa",
            "planType": "blok",
            "period": "II chorak",
            "teacher": "O‘qituvchi",
            "coordinator": "Koordinator",
            "subject": "Fan",
            "className": "5-A",
            "hours": 10,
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
            "number": "TM-22/26",
            "title": "Noto‘g‘ri tur",
            "planType": "sport_klubi",
            "period": "I chorak",
            "teacher": "O‘qituvchi",
            "coordinator": "Koordinator",
            "subject": "Fan",
            "className": "5-A",
            "hours": 10,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri reja turi.",
        },
    )
    assert bad.status_code == 400

    bad_hours = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "TM-23/26",
            "title": "Noto‘g‘ri soat",
            "planType": "chorak",
            "period": "I chorak",
            "teacher": "O‘qituvchi",
            "coordinator": "Koordinator",
            "subject": "Fan",
            "className": "5-A",
            "hours": 600,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri soat oralig‘i.",
        },
    )
    assert bad_hours.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "tasdiqlangan",
            "action": "Direktor tasdiqladi.",
            "hours": 22,
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "tasdiqlangan"
    assert toggled.json()["entry"]["hasAction"] is True
    assert toggled.json()["entry"]["isApproved"] is True
    assert toggled.json()["entry"]["hours"] == 22

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Madina"
    assert board_view["panels"][0]["plansCount"] == 1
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
    assert pub3.json()["plansCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "panelId": "x",
            "title": "Test",
            "planType": "chorak",
            "period": "I chorak",
            "teacher": "O‘qituvchi",
            "coordinator": "Koordinator",
            "subject": "Fan",
            "className": "5-A",
            "hours": 10,
            "contact": "+998901234567",
            "note": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
