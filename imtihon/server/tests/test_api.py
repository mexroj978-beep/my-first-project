"""IMTIHON API tests."""

from __future__ import annotations

from datetime import date, timedelta

from fastapi.testclient import TestClient

from imtihon.server.main import app
from imtihon.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.teachers = fresh.teachers
    store.boards = fresh.boards
    store.exams = fresh.exams
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "IMTIHON"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "yozma" in meta["types"]
    assert meta["demoBoardCode"] == "7AIMTN"

    pub = client.get("/api/public/board/7AIMTN")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["name"] == "1-son maktab imtihonlari"
    assert body["examsCount"] >= 1
    assert body["upcomingCount"] >= 1
    assert any(e["isUpcoming"] for e in body["exams"])


def test_teacher_flow_board_and_exams() -> None:
    reg = client.post(
        "/api/teachers/register",
        json={"name": "Nilufar", "phone": "+998901234567"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/boards",
        headers=headers,
        json={"name": "5-son imtihonlar", "school": "5-son maktab"},
    )
    assert created.status_code == 200
    board_id = created.json()["board"]["id"]
    board_code = created.json()["board"]["code"]

    exam_date = (date.today() + timedelta(days=3)).isoformat()
    exam = client.post(
        "/api/exams",
        headers=headers,
        json={
            "boardId": board_id,
            "subject": "Kimyo",
            "klass": "9-B",
            "examDate": exam_date,
            "examType": "test",
            "status": "rejalashtirilgan",
            "room": "215",
            "note": "30 ta savol",
        },
    )
    assert exam.status_code == 200
    exam_id = exam.json()["exam"]["id"]
    assert exam.json()["exam"]["typeLabel"] == "Test"
    assert exam.json()["exam"]["isUpcoming"] is True

    # Duplicate subject+klass+date rejected
    dup = client.post(
        "/api/exams",
        headers=headers,
        json={
            "boardId": board_id,
            "subject": "Kimyo",
            "klass": "9-B",
            "examDate": exam_date,
            "examType": "yozma",
        },
    )
    assert dup.status_code == 400

    # Invalid type
    bad = client.post(
        "/api/exams",
        headers=headers,
        json={
            "boardId": board_id,
            "subject": "Biologiya",
            "klass": "9-B",
            "examDate": exam_date,
            "examType": "quiz",
        },
    )
    assert bad.status_code == 400

    toggled = client.patch(
        f"/api/exams/{exam_id}/status",
        headers=headers,
        json={"status": "yakunlangan"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["exam"]["status"] == "yakunlangan"
    assert toggled.json()["exam"]["isUpcoming"] is False

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    desk = me.json()
    assert desk["teacher"]["name"] == "Nilufar"
    assert desk["boards"][0]["examsCount"] == 1
    assert desk["boards"][0]["statusCounts"]["yakunlangan"] == 1

    pub = client.get(f"/api/public/board/{board_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["teacherName"] == "Nilufar"
    assert body["statusCounts"]["yakunlangan"] == 1
    assert body["exams"][0]["subject"] == "Kimyo"

    deleted = client.delete(f"/api/exams/{exam_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/board/{board_code}")
    assert pub2.json()["examsCount"] == 0


def test_public_board_not_found() -> None:
    res = client.get("/api/public/board/XXXXXX")
    assert res.status_code == 404


def test_exams_require_auth() -> None:
    res = client.post(
        "/api/exams",
        json={
            "boardId": "x",
            "subject": "Test",
            "klass": "7-A",
            "examDate": "2026-09-01",
            "examType": "yozma",
        },
    )
    assert res.status_code == 401
