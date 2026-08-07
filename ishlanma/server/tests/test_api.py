"""ISHLANMA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from ishlanma.server.main import app
from ishlanma.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.teachers = fresh.teachers
    store.panels = fresh.panels
    store.entries = fresh.entries
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "ISHLANMA"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "matematika" in meta["subjects"]
    assert "ona_tili" in meta["subjects"]
    assert "kirish" in meta["kinds"]
    assert "asosiy" in meta["kinds"]
    assert "baholash" in meta["kinds"]
    assert "suhbat" in meta["methods"]
    assert "amaliyot" in meta["methods"]
    assert "guruh" in meta["methods"]
    assert "loyiha" in meta["statuses"]
    assert "tekshiruvda" in meta["statuses"]
    assert "tasdiqlangan" in meta["statuses"]
    assert "otkazildi" in meta["statuses"]
    assert "yopiq" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AISHL"
    assert meta["durationMin"] == 5
    assert meta["durationMax"] == 90
    assert meta["plansCount"] >= 5

    pub = client.get("/api/public/panel/7AISHL")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AISHL"
    assert body["panel"]["school"] == "1-son maktab"
    assert body["panel"]["className"] == "7-A"
    assert all(e["status"] != "arxiv" for e in body["entries"])
    assert all("contact" not in e for e in body["entries"])
    assert body["plansCount"] >= 4
    assert body["approvedCount"] >= 1
    assert body["draftCount"] >= 1
    assert "Kvadrat tenglamalar — kirish" in [e["title"] for e in body["entries"]]
    assert "I-01/26" in [e["number"] for e in body["entries"]]


def test_public_submit_and_teacher_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AISHL/entries",
        json={
            "title": "Trigonometriya — amaliyot",
            "kind": "asosiy",
            "method": "amaliyot",
            "subject": "matematika",
            "date": "2026-03-20",
            "className": "7-A",
            "teacher": "Dilnoza Karimova",
            "duration": 30,
            "outcome": "Sinus va kosinus qo‘llanadi",
            "contact": "+998901112233",
            "notes": "Doskada 2 misol, mustaqil 4 misol.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "loyiha"
    assert entry["subjectLabel"] == "Matematika"
    assert entry["kindLabel"] == "Asosiy qism"
    assert entry["methodLabel"] == "Amaliyot"
    assert entry["isDraft"] is True
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7AISHL").json()
    assert any(e["title"] == "Trigonometriya — amaliyot" for e in pub["entries"])

    reg = client.post(
        "/api/teachers/register",
        json={"name": "Madina", "phone": "+998909998877"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/panels",
        headers=headers,
        json={
            "name": "8-B ishlanmalar",
            "school": "12-son maktab",
            "className": "8-B",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    panel_id = created.json()["panel"]["id"]
    panel_code = created.json()["panel"]["code"]
    assert created.json()["panel"]["className"] == "8-B"
    assert created.json()["panel"]["term"] == "2025–2026"

    entry_res = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "I-21/26",
            "title": "Kimyoviy reaksiyalar — lab",
            "kind": "baholash",
            "method": "tadqiqot",
            "subject": "kimyo",
            "date": "2026-04-01",
            "className": "8-B",
            "teacher": "Madina",
            "duration": 45,
            "outcome": "Laboratoriya hisoboti yoziladi",
            "status": "loyiha",
            "contact": "lola@maktab.uz",
            "notes": "Xavfsizlik qoidalari eslatiladi.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "I-21/26"
    assert entry_res.json()["entry"]["subjectLabel"] == "Kimyo"
    assert entry_res.json()["entry"]["isLong"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "I-21/26",
            "title": "Boshqa",
            "kind": "boshqa",
            "method": "boshqa",
            "subject": "boshqa",
            "className": "1-A",
            "teacher": "Test",
            "duration": 15,
            "outcome": "Takroriy raqam tekshiruvi",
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
            "number": "I-22/26",
            "title": "Test",
            "kind": "astronomiya",
            "method": "suhbat",
            "subject": "matematika",
            "className": "1-A",
            "teacher": "Test",
            "duration": 15,
            "outcome": "Noto‘g‘ri tur tekshiruvi",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri ishlanma turi.",
        },
    )
    assert bad.status_code == 400

    bad_duration = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "I-23/26",
            "title": "Test",
            "kind": "kirish",
            "method": "suhbat",
            "subject": "matematika",
            "className": "1-A",
            "teacher": "Test",
            "duration": 120,
            "outcome": "Noto‘g‘ri davomiylik",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri davomiylik.",
        },
    )
    assert bad_duration.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "tasdiqlangan",
            "duration": 40,
            "notes": "Metodbirlashmada tasdiqlandi.",
            "outcome": "Laboratoriya hisoboti baholanadi",
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "tasdiqlangan"
    assert toggled.json()["entry"]["duration"] == 40
    assert toggled.json()["entry"]["isApproved"] is True
    assert toggled.json()["entry"]["isLong"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    view = me.json()
    assert view["teacher"]["name"] == "Madina"
    assert view["panels"][0]["plansCount"] == 1
    assert view["panels"][0]["statusCounts"]["tasdiqlangan"] == 1
    assert view["panels"][0]["averageDuration"] == 40.0
    assert view["panels"][0]["entries"][0]["contact"] == "lola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["teacherName"] == "Madina"
    assert body["statusCounts"]["tasdiqlangan"] == 1
    assert body["entries"][0]["title"] == "Kimyoviy reaksiyalar — lab"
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
            "kind": "kirish",
            "method": "suhbat",
            "subject": "matematika",
            "className": "1-A",
            "teacher": "Test",
            "duration": 15,
            "outcome": "Avtorizatsiya tekshiruvi",
            "contact": "+998901234567",
            "notes": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
