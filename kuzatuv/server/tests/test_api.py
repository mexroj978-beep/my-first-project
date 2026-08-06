"""KUZATUV API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from kuzatuv.server.main import app
from kuzatuv.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.coordinators = fresh.coordinators
    store.panels = fresh.panels
    store.entries = fresh.entries
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "KUZATUV"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "ochiq_dars" in meta["kinds"]
    assert "oddiy" in meta["kinds"]
    assert "integratsiya" in meta["kinds"]
    assert "nazorat" in meta["kinds"]
    assert "mentorlik" in meta["kinds"]
    assert meta["priorities"] == ["past", "oddiy", "yuqori"]
    assert "yangi" in meta["statuses"]
    assert "rejalashtirilgan" in meta["statuses"]
    assert "otkazilgan" in meta["statuses"]
    assert "baholangan" in meta["statuses"]
    assert "yopilgan" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AKUZV"
    assert meta["scoreMin"] == 1
    assert meta["scoreMax"] == 5
    assert meta["recordsCount"] >= 5

    pub = client.get("/api/public/panel/7AKUZV")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AKUZV"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(e["status"] != "arxiv" for e in body["entries"])
    assert all("contact" not in e for e in body["entries"])
    assert body["recordsCount"] >= 4
    assert body["highPriorityCount"] >= 1
    assert body["plannedCount"] >= 1
    assert "Matematika — foizlar mavzusi" in [e["title"] for e in body["entries"]]
    assert "K-01/26" in [e["number"] for e in body["entries"]]


def test_public_submit_and_coordinator_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AKUZV/entries",
        json={
            "title": "Kimyo — reaksiyalar",
            "kind": "oddiy",
            "date": "2026-03-20",
            "teacher": "Aziza Nurmatova",
            "subject": "Kimyo",
            "className": "8-A",
            "observer": "Mehmon metodist",
            "priority": "oddiy",
            "contact": "+998901112233",
            "notes": "Laboratoriya xavfsizligi va o‘quvchi faolligi kuzatiladi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "yangi"
    assert entry["kindLabel"] == "Oddiy kuzatuv"
    assert entry["isNew"] is True
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7AKUZV").json()
    assert any(e["title"] == "Kimyo — reaksiyalar" for e in pub["entries"])

    reg = client.post(
        "/api/coordinators/register",
        json={"name": "Madina", "phone": "+998909998877"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/panels",
        headers=headers,
        json={
            "name": "12-son kuzatuv",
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
            "number": "K-21/26",
            "title": "Biologiya — hujayra",
            "kind": "ochiq_dars",
            "date": "2026-04-01",
            "teacher": "Lola Karimova",
            "subject": "Biologiya",
            "className": "9-B",
            "observer": "Madina",
            "score": 4,
            "priority": "yuqori",
            "status": "yangi",
            "contact": "lola@maktab.uz",
            "notes": "Mikroskop bilan amaliy ish — ochiq dars.",
            "conclusion": "",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "K-21/26"
    assert entry_res.json()["entry"]["kindLabel"] == "Ochiq dars"
    assert entry_res.json()["entry"]["isHighPriority"] is True
    assert entry_res.json()["entry"]["hasScore"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "K-21/26",
            "title": "Boshqa",
            "kind": "oddiy",
            "teacher": "Test",
            "subject": "Test",
            "className": "1-A",
            "observer": "Test",
            "contact": "+998901234567",
            "notes": "Takroriy raqam tekshiruvi uchun.",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "K-22/26",
            "title": "Test",
            "kind": "astronomiya",
            "teacher": "Test",
            "subject": "Test",
            "className": "1-A",
            "observer": "Test",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri tur tekshiruvi.",
        },
    )
    assert bad.status_code == 400

    bad_score = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "K-23/26",
            "title": "Test",
            "kind": "oddiy",
            "teacher": "Test",
            "subject": "Test",
            "className": "1-A",
            "observer": "Test",
            "score": 9,
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri baho.",
        },
    )
    assert bad_score.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "baholangan",
            "priority": "yuqori",
            "score": 5,
            "conclusion": "Namuna ochiq dars — yosh o‘qituvchilarga tavsiya.",
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "baholangan"
    assert toggled.json()["entry"]["score"] == 5
    assert toggled.json()["entry"]["hasConclusion"] is True
    assert toggled.json()["entry"]["isScored"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    panel_view = me.json()
    assert panel_view["coordinator"]["name"] == "Madina"
    assert panel_view["panels"][0]["recordsCount"] == 1
    assert panel_view["panels"][0]["statusCounts"]["baholangan"] == 1
    assert panel_view["panels"][0]["averageScore"] == 5.0
    assert panel_view["panels"][0]["entries"][0]["contact"] == "lola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["coordinatorName"] == "Madina"
    assert body["statusCounts"]["baholangan"] == 1
    assert body["entries"][0]["title"] == "Biologiya — hujayra"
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
            "kind": "oddiy",
            "teacher": "Test",
            "subject": "Test",
            "className": "1-A",
            "observer": "Test",
            "contact": "+998901234567",
            "notes": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
