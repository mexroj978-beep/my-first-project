"""DAFTAR API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from daftar.server.main import app
from daftar.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.teachers = fresh.teachers
    store.daftars = fresh.daftars
    store.entries = fresh.entries
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "DAFTAR"


def test_meta_and_demo_daftar() -> None:
    meta = client.get("/api/meta").json()
    assert "matematika" in meta["subjects"]
    assert "ona_tili" in meta["subjects"]
    assert "ingliz" in meta["subjects"]
    assert "fizika" in meta["subjects"]
    assert "joriy" in meta["markKinds"]
    assert "nazorat" in meta["markKinds"]
    assert "chorak" in meta["markKinds"]
    assert meta["hours"] == ["1", "2", "3", "4", "5", "6"]
    assert "yozildi" in meta["statuses"]
    assert "tekshirildi" in meta["statuses"]
    assert "tasdiqlandi" in meta["statuses"]
    assert "tuzatildi" in meta["statuses"]
    assert "yopiq" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoDaftarCode"] == "7ADAFT"
    assert meta["gradeMin"] == 1
    assert meta["gradeMax"] == 5
    assert meta["recordsCount"] >= 5

    pub = client.get("/api/public/daftar/7ADAFT")
    assert pub.status_code == 200
    body = pub.json()
    assert body["daftar"]["code"] == "7ADAFT"
    assert body["daftar"]["school"] == "1-son maktab"
    assert body["daftar"]["className"] == "7-A"
    assert all(e["status"] != "arxiv" for e in body["entries"])
    assert all("contact" not in e for e in body["entries"])
    assert body["recordsCount"] >= 4
    assert body["confirmedCount"] >= 1
    assert body["writtenCount"] >= 1
    assert "Kvadrat tenglamalar" in [e["title"] for e in body["entries"]]
    assert "D-01/26" in [e["number"] for e in body["entries"]]


def test_public_submit_and_teacher_flow() -> None:
    submitted = client.post(
        "/api/public/daftar/7ADAFT/entries",
        json={
            "title": "Trigonometriya asoslari",
            "subject": "matematika",
            "markKind": "yozma",
            "hour": "2",
            "date": "2026-03-20",
            "student": "Aziza Nurmatova",
            "className": "7-A",
            "teacher": "Dilnoza Karimova",
            "grade": 4,
            "contact": "+998901112233",
            "notes": "Yozma ish topshirildi va baholandi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "yozildi"
    assert entry["subjectLabel"] == "Matematika"
    assert entry["markKindLabel"] == "Yozma ish"
    assert entry["isWritten"] is True
    assert "contact" not in entry

    pub = client.get("/api/public/daftar/7ADAFT").json()
    assert any(e["title"] == "Trigonometriya asoslari" for e in pub["entries"])

    reg = client.post(
        "/api/teachers/register",
        json={"name": "Madina", "phone": "+998909998877"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/daftars",
        headers=headers,
        json={
            "name": "8-B sinf daftari",
            "school": "12-son maktab",
            "className": "8-B",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    daftar_id = created.json()["daftar"]["id"]
    daftar_code = created.json()["daftar"]["code"]
    assert created.json()["daftar"]["className"] == "8-B"
    assert created.json()["daftar"]["term"] == "2025–2026"

    entry_res = client.post(
        "/api/entries",
        headers=headers,
        json={
            "daftarId": daftar_id,
            "number": "D-21/26",
            "title": "Kimyoviy reaksiyalar",
            "subject": "kimyo",
            "markKind": "nazorat",
            "hour": "3",
            "date": "2026-04-01",
            "student": "Lola Karimova",
            "className": "8-B",
            "teacher": "Madina",
            "grade": 4,
            "status": "yozildi",
            "contact": "lola@maktab.uz",
            "notes": "Nazorat ishi natijasi.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "D-21/26"
    assert entry_res.json()["entry"]["subjectLabel"] == "Kimyo"
    assert entry_res.json()["entry"]["hasGrade"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "daftarId": daftar_id,
            "number": "D-21/26",
            "title": "Boshqa",
            "subject": "boshqa",
            "markKind": "joriy",
            "hour": "1",
            "student": "Test",
            "className": "1-A",
            "teacher": "Test",
            "contact": "+998901234567",
            "notes": "Takroriy raqam tekshiruvi uchun.",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "daftarId": daftar_id,
            "number": "D-22/26",
            "title": "Test",
            "subject": "astronomiya",
            "markKind": "joriy",
            "hour": "1",
            "student": "Test",
            "className": "1-A",
            "teacher": "Test",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri fan tekshiruvi.",
        },
    )
    assert bad.status_code == 400

    bad_grade = client.post(
        "/api/entries",
        headers=headers,
        json={
            "daftarId": daftar_id,
            "number": "D-23/26",
            "title": "Test",
            "subject": "matematika",
            "markKind": "joriy",
            "hour": "1",
            "student": "Test",
            "className": "1-A",
            "teacher": "Test",
            "grade": 9,
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri baho.",
        },
    )
    assert bad_grade.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "tasdiqlandi",
            "grade": 5,
            "notes": "Tekshiruvdan o‘tdi — baho 5.",
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "tasdiqlandi"
    assert toggled.json()["entry"]["grade"] == 5
    assert toggled.json()["entry"]["isConfirmed"] is True
    assert toggled.json()["entry"]["isHighGrade"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    view = me.json()
    assert view["teacher"]["name"] == "Madina"
    assert view["daftars"][0]["recordsCount"] == 1
    assert view["daftars"][0]["statusCounts"]["tasdiqlandi"] == 1
    assert view["daftars"][0]["averageGrade"] == 5.0
    assert view["daftars"][0]["entries"][0]["contact"] == "lola@maktab.uz"

    pub2 = client.get(f"/api/public/daftar/{daftar_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["daftar"]["teacherName"] == "Madina"
    assert body["statusCounts"]["tasdiqlandi"] == 1
    assert body["entries"][0]["title"] == "Kimyoviy reaksiyalar"
    assert "contact" not in body["entries"][0]

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/daftar/{daftar_code}")
    assert pub3.json()["recordsCount"] == 0


def test_public_daftar_not_found() -> None:
    res = client.get("/api/public/daftar/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "daftarId": "x",
            "title": "Test",
            "subject": "matematika",
            "markKind": "joriy",
            "hour": "1",
            "student": "Test",
            "className": "1-A",
            "teacher": "Test",
            "contact": "+998901234567",
            "notes": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
