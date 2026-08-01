"""VAZIFA API tests."""

from __future__ import annotations

from datetime import date, timedelta

from fastapi.testclient import TestClient

from vazifa.server.main import app
from vazifa.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    """Reset store between tests."""
    fresh = Store()
    store.teachers = fresh.teachers
    store.classes = fresh.classes
    store.assignments = fresh.assignments
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "VAZIFA"


def test_meta_and_demo_class() -> None:
    meta = client.get("/api/meta").json()
    assert "Matematika" in meta["subjects"]
    assert meta["demoClassCode"] == "7ADEMO"

    pub = client.get("/api/public/class/7ADEMO")
    assert pub.status_code == 200
    body = pub.json()
    assert body["class"]["name"] == "7-A sinf"
    assert len(body["assignments"]) >= 1


def test_teacher_flow_create_class_and_assignment() -> None:
    reg = client.post(
        "/api/teachers/register",
        json={"name": "Aziza", "phone": "+998901234567"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/classes",
        headers=headers,
        json={"name": "9-B sinf", "school": "5-son maktab"},
    )
    assert created.status_code == 200
    class_id = created.json()["class"]["id"]
    code = created.json()["class"]["code"]
    assert len(code) == 6

    due = (date.today() + timedelta(days=2)).isoformat()
    assign = client.post(
        "/api/assignments",
        headers=headers,
        json={
            "classId": class_id,
            "subject": "Fizika",
            "title": "Nyuton qonunlari",
            "description": "1–10 mashqlar",
            "dueDate": due,
        },
    )
    assert assign.status_code == 200
    assert assign.json()["assignment"]["subject"] == "Fizika"

    listed = client.get(f"/api/classes/{class_id}/assignments", headers=headers)
    assert listed.status_code == 200
    assert any(a["title"] == "Nyuton qonunlari" for a in listed.json()["assignments"])

    pub = client.get(f"/api/public/class/{code}")
    assert pub.status_code == 200
    assert pub.json()["class"]["teacherName"] == "Aziza"


def test_public_class_not_found() -> None:
    res = client.get("/api/public/class/XXXXXX")
    assert res.status_code == 404


def test_assignment_requires_auth() -> None:
    res = client.post(
        "/api/assignments",
        json={
            "classId": "x",
            "subject": "Matematika",
            "title": "Test",
            "description": "Desc",
            "dueDate": date.today().isoformat(),
        },
    )
    assert res.status_code == 401
