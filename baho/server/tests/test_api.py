"""BAHO API tests."""

from __future__ import annotations

from datetime import date

from fastapi.testclient import TestClient

from baho.server.main import app
from baho.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.teachers = fresh.teachers
    store.classes = fresh.classes
    store.students = fresh.students
    store.grades = fresh.grades
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "BAHO"


def test_meta_and_demo_student() -> None:
    meta = client.get("/api/meta").json()
    assert "Matematika" in meta["subjects"]
    assert meta["demoStudentCode"] == "ALI7A"

    pub = client.get("/api/public/student/ALI7A")
    assert pub.status_code == 200
    body = pub.json()
    assert body["student"]["name"] == "Ali Valiyev"
    assert body["average"] is not None
    assert len(body["grades"]) >= 1
    assert "Matematika" in body["averagesBySubject"]


def test_teacher_flow_class_student_grade() -> None:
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

    student = client.post(
        "/api/students",
        headers=headers,
        json={"classId": class_id, "name": "Sardor", "code": "SAR8B"},
    )
    assert student.status_code == 200
    student_id = student.json()["student"]["id"]
    assert student.json()["student"]["code"] == "SAR8B"

    grade = client.post(
        "/api/grades",
        headers=headers,
        json={
            "studentId": student_id,
            "subject": "Kimyo",
            "score": 5,
            "note": "Laboratoriya",
            "date": date.today().isoformat(),
        },
    )
    assert grade.status_code == 200
    assert grade.json()["grade"]["score"] == 5

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    desk = me.json()
    assert desk["teacher"]["name"] == "Nodira"
    assert len(desk["classes"]) == 1
    assert desk["classes"][0]["students"][0]["name"] == "Sardor"

    pub = client.get("/api/public/student/SAR8B")
    assert pub.status_code == 200
    assert pub.json()["class"]["teacherName"] == "Nodira"
    assert pub.json()["average"] == 5


def test_duplicate_student_code() -> None:
    reg = client.post(
        "/api/teachers/register",
        json={"name": "Bobur", "phone": "+998909998877"},
    )
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    class_id = client.post(
        "/api/classes",
        headers=headers,
        json={"name": "9-A", "school": "2-son"},
    ).json()["class"]["id"]

    first = client.post(
        "/api/students",
        headers=headers,
        json={"classId": class_id, "name": "Aziz", "code": "ALI7A"},
    )
    assert first.status_code == 400


def test_public_student_not_found() -> None:
    res = client.get("/api/public/student/XXXXX")
    assert res.status_code == 404


def test_grade_requires_auth() -> None:
    res = client.post(
        "/api/grades",
        json={
            "studentId": "x",
            "subject": "Matematika",
            "score": 4,
            "note": "",
            "date": date.today().isoformat(),
        },
    )
    assert res.status_code == 401
