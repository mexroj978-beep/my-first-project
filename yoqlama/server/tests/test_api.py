"""YOQLAMA API tests."""

from __future__ import annotations

from datetime import date

from fastapi.testclient import TestClient

from yoqlama.server.main import app
from yoqlama.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.teachers = fresh.teachers
    store.classes = fresh.classes
    store.students = fresh.students
    store.records = fresh.records
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "YOQLAMA"


def test_meta_and_demo_class() -> None:
    meta = client.get("/api/meta").json()
    assert "keldi" in meta["statuses"]
    assert meta["demoClassCode"] == "7AYQMA"

    pub = client.get("/api/public/class/7AYQMA")
    assert pub.status_code == 200
    body = pub.json()
    assert body["class"]["name"] == "7-A sinf"
    assert body["studentsCount"] >= 1
    assert body["recordsCount"] >= 1
    assert len(body["days"]) >= 1


def test_teacher_flow_student_attendance() -> None:
    reg = client.post(
        "/api/teachers/register",
        json={"name": "Nodira", "phone": "+998901234567"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/classes",
        headers=headers,
        json={"name": "8-B sinf", "school": "5-son maktab"},
    )
    assert created.status_code == 200
    class_id = created.json()["class"]["id"]
    class_code = created.json()["class"]["code"]

    s1 = client.post(
        "/api/students",
        headers=headers,
        json={"classId": class_id, "name": "Aziza Karimova", "number": 1},
    )
    assert s1.status_code == 200
    student_id = s1.json()["student"]["id"]

    s2 = client.post(
        "/api/students",
        headers=headers,
        json={"classId": class_id, "name": "Sardor Aliyev"},
    )
    assert s2.status_code == 200
    student2_id = s2.json()["student"]["id"]
    assert s2.json()["student"]["number"] == 2

    # Duplicate number rejected
    dup = client.post(
        "/api/students",
        headers=headers,
        json={"classId": class_id, "name": "Boshqa", "number": 1},
    )
    assert dup.status_code == 400

    today = date.today().isoformat()
    att = client.post(
        "/api/attendance",
        headers=headers,
        json={
            "classId": class_id,
            "date": today,
            "marks": [
                {"studentId": student_id, "status": "keldi"},
                {"studentId": student2_id, "status": "kelmadi", "note": "Kasallik"},
            ],
        },
    )
    assert att.status_code == 200
    assert att.json()["count"] == 2

    # Update same day
    att2 = client.post(
        "/api/attendance",
        headers=headers,
        json={
            "classId": class_id,
            "date": today,
            "marks": [
                {"studentId": student2_id, "status": "kechikdi", "note": ""},
            ],
        },
    )
    assert att2.status_code == 200

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    desk = me.json()
    assert desk["teacher"]["name"] == "Nodira"
    assert desk["classes"][0]["studentsCount"] == 2

    pub = client.get(f"/api/public/class/{class_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["class"]["teacherName"] == "Nodira"
    assert body["totals"]["keldi"] >= 1
    day = next(d for d in body["days"] if d["date"] == today)
    statuses = {m["studentId"]: m["status"] for m in day["marks"]}
    assert statuses[student_id] == "keldi"
    assert statuses[student2_id] == "kechikdi"

    deleted = client.delete(f"/api/students/{student2_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/class/{class_code}")
    assert pub2.json()["studentsCount"] == 1


def test_public_class_not_found() -> None:
    res = client.get("/api/public/class/XXXXXX")
    assert res.status_code == 404


def test_attendance_requires_auth() -> None:
    res = client.post(
        "/api/attendance",
        json={
            "classId": "x",
            "date": date.today().isoformat(),
            "marks": [{"studentId": "y", "status": "keldi"}],
        },
    )
    assert res.status_code == 401
