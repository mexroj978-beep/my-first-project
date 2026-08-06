"""SUHBAT API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from suhbat.server.main import app
from suhbat.server.store import Store, store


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
    assert res.json()["app"] == "SUHBAT"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "individual" in meta["kinds"]
    assert "umumiy" in meta["kinds"]
    assert "chorak" in meta["kinds"]
    assert "muammo" in meta["kinds"]
    assert "akademik" in meta["kinds"]
    assert "baho" in meta["needs"]
    assert "davomat" in meta["needs"]
    assert "xulq" in meta["needs"]
    assert meta["priorities"] == ["past", "oddiy", "yuqori"]
    assert "yangi" in meta["statuses"]
    assert "rejalashtirilgan" in meta["statuses"]
    assert "jarayonda" in meta["statuses"]
    assert "baholangan" in meta["statuses"]
    assert "yopilgan" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7ASUHB"
    assert meta["scoreMin"] == 1
    assert meta["scoreMax"] == 5
    assert meta["recordsCount"] >= 5

    pub = client.get("/api/public/panel/7ASUHB")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7ASUHB"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(e["status"] != "arxiv" for e in body["entries"])
    assert all("contact" not in e for e in body["entries"])
    assert body["recordsCount"] >= 4
    assert body["highPriorityCount"] >= 1
    assert body["plannedCount"] >= 1
    assert body["inProgressCount"] >= 1
    assert "Baholar bo‘yicha individual suhbat" in [e["title"] for e in body["entries"]]
    assert "S-01/26" in [e["number"] for e in body["entries"]]


def test_public_submit_and_coordinator_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7ASUHB/entries",
        json={
            "title": "Uy vazifa tartibi suhbatlari",
            "kind": "individual",
            "need": "uyvazifa",
            "date": "2026-03-20",
            "student": "Aziza Nurmatova",
            "className": "7-A",
            "specialist": "Sinf rahbari",
            "priority": "oddiy",
            "contact": "+998901112233",
            "notes": "Haftalik uy vazifa nazoratini kelishish.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "yangi"
    assert entry["kindLabel"] == "Individual suhbat"
    assert entry["needLabel"] == "Uy vazifa"
    assert entry["isNew"] is True
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7ASUHB").json()
    assert any(e["title"] == "Uy vazifa tartibi suhbatlari" for e in pub["entries"])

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
            "name": "12-son suhbatlar",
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
            "number": "S-21/26",
            "title": "Davomat suhbatlari",
            "kind": "muammo",
            "need": "davomat",
            "date": "2026-04-01",
            "student": "Lola Karimova",
            "className": "5-B",
            "specialist": "Madina",
            "score": 4,
            "priority": "yuqori",
            "status": "yangi",
            "contact": "lola@maktab.uz",
            "notes": "Kechikishlar haqida ota bilan suhbat.",
            "conclusion": "",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "S-21/26"
    assert entry_res.json()["entry"]["kindLabel"] == "Muammo / intizom"
    assert entry_res.json()["entry"]["isHighPriority"] is True
    assert entry_res.json()["entry"]["hasScore"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "S-21/26",
            "title": "Boshqa",
            "kind": "individual",
            "need": "boshqa",
            "student": "Test",
            "className": "1-A",
            "specialist": "Test",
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
            "number": "S-22/26",
            "title": "Test",
            "kind": "astronomiya",
            "need": "boshqa",
            "student": "Test",
            "className": "1-A",
            "specialist": "Test",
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
            "number": "S-23/26",
            "title": "Test",
            "kind": "individual",
            "need": "boshqa",
            "student": "Test",
            "className": "1-A",
            "specialist": "Test",
            "score": 9,
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri natija.",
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
            "conclusion": "Ota kelishdi — davomat yaxshilandi.",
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
    assert body["entries"][0]["title"] == "Davomat suhbatlari"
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
            "kind": "individual",
            "need": "boshqa",
            "student": "Test",
            "className": "1-A",
            "specialist": "Test",
            "contact": "+998901234567",
            "notes": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
