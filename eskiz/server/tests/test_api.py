"""ESKIZ API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from eskiz.server.main import app
from eskiz.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.teachers = fresh.teachers
    store.classes = fresh.classes
    store.lessons = fresh.lessons
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "ESKIZ"


def test_meta_and_demo_class() -> None:
    meta = client.get("/api/meta").json()
    assert "Matematika" in meta["subjects"]
    assert "Dushanba" in meta["days"]
    assert meta["demoClassCode"] == "7AESKZ"

    pub = client.get("/api/public/class/7AESKZ")
    assert pub.status_code == 200
    body = pub.json()
    assert body["class"]["name"] == "7-A sinf"
    assert body["lessonsCount"] >= 1
    assert body["grid"]["Dushanba"]["1"]["subject"] == "Matematika"


def test_teacher_flow_class_lesson() -> None:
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

    lesson = client.post(
        "/api/lessons",
        headers=headers,
        json={
            "classId": class_id,
            "day": "Seshanba",
            "period": 2,
            "subject": "Kimyo",
            "room": "Lab-3",
        },
    )
    assert lesson.status_code == 200
    assert lesson.json()["lesson"]["subject"] == "Kimyo"
    lesson_id = lesson.json()["lesson"]["id"]

    # Duplicate slot rejected
    dup = client.post(
        "/api/lessons",
        headers=headers,
        json={
            "classId": class_id,
            "day": "Seshanba",
            "period": 2,
            "subject": "Fizika",
            "room": "304",
        },
    )
    assert dup.status_code == 400

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    desk = me.json()
    assert desk["teacher"]["name"] == "Nodira"
    assert len(desk["classes"]) == 1
    assert desk["classes"][0]["lessonsCount"] == 1

    pub = client.get(f"/api/public/class/{class_code}")
    assert pub.status_code == 200
    assert pub.json()["class"]["teacherName"] == "Nodira"
    assert pub.json()["grid"]["Seshanba"]["2"]["room"] == "Lab-3"

    deleted = client.delete(f"/api/lessons/{lesson_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/class/{class_code}")
    assert pub2.json()["lessonsCount"] == 0


def test_public_class_not_found() -> None:
    res = client.get("/api/public/class/XXXXXX")
    assert res.status_code == 404


def test_lesson_requires_auth() -> None:
    res = client.post(
        "/api/lessons",
        json={
            "classId": "x",
            "day": "Dushanba",
            "period": 1,
            "subject": "Matematika",
            "room": "101",
        },
    )
    assert res.status_code == 401
