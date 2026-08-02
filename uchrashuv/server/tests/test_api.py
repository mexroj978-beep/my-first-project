"""UCHRASHUV API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from uchrashuv.server.main import app
from uchrashuv.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.teachers = fresh.teachers
    store.boards = fresh.boards
    store.meetings = fresh.meetings
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "UCHRASHUV"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "umumiy" in meta["kinds"]
    assert "ochiq" in meta["statuses"]
    assert meta["demoBoardCode"] == "7AUCHR"

    pub = client.get("/api/public/board/7AUCHR")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["school"] == "1-son maktab"
    assert body["meetingsCount"] >= 1
    assert body["openCount"] >= 1
    assert any(m["isOpen"] for m in body["meetings"])


def test_teacher_flow_board_and_meetings() -> None:
    reg = client.post(
        "/api/teachers/register",
        json={"name": "Sardor", "phone": "+998901234567"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/boards",
        headers=headers,
        json={
            "name": "5-A uchrashuvlari",
            "school": "5-son maktab",
            "term": "Bahor",
        },
    )
    assert created.status_code == 200
    board_id = created.json()["board"]["id"]
    board_code = created.json()["board"]["code"]
    assert created.json()["board"]["term"] == "Bahor"

    meeting = client.post(
        "/api/meetings",
        headers=headers,
        json={
            "boardId": board_id,
            "title": "Ona bilan suhbat",
            "kind": "shaxsiy",
            "meetDate": "2026-09-01",
            "meetTime": "15:30",
            "durationMins": 20,
            "room": "Kabinet 3",
            "teacherName": "O. Nazarov",
            "status": "ochiq",
            "note": "Davomat haqida",
        },
    )
    assert meeting.status_code == 200
    meeting_id = meeting.json()["meeting"]["id"]
    assert meeting.json()["meeting"]["meetTime"] == "15:30"
    assert meeting.json()["meeting"]["kindLabel"] == "Shaxsiy suhbat"
    assert meeting.json()["meeting"]["isOpen"] is True

    # Duplicate title+date+time rejected
    dup = client.post(
        "/api/meetings",
        headers=headers,
        json={
            "boardId": board_id,
            "title": "Ona bilan suhbat",
            "kind": "shaxsiy",
            "meetDate": "2026-09-01",
            "meetTime": "15:30",
        },
    )
    assert dup.status_code == 400

    # Invalid kind
    bad = client.post(
        "/api/meetings",
        headers=headers,
        json={
            "boardId": board_id,
            "title": "Boshqa",
            "kind": "ovqat",
            "meetDate": "2026-09-02",
            "meetTime": "16:00",
        },
    )
    assert bad.status_code == 400

    # Invalid date
    bad_date = client.post(
        "/api/meetings",
        headers=headers,
        json={
            "boardId": board_id,
            "title": "Sana xato",
            "kind": "fan",
            "meetDate": "32-13-2026",
            "meetTime": "16:00",
        },
    )
    assert bad_date.status_code == 400

    # Invalid time
    bad_time = client.post(
        "/api/meetings",
        headers=headers,
        json={
            "boardId": board_id,
            "title": "Vaqt xato",
            "kind": "fan",
            "meetDate": "2026-09-03",
            "meetTime": "25:90",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/meetings/{meeting_id}/status",
        headers=headers,
        json={"status": "band"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["meeting"]["status"] == "band"
    assert toggled.json()["meeting"]["isOpen"] is False

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    desk = me.json()
    assert desk["teacher"]["name"] == "Sardor"
    assert desk["boards"][0]["meetingsCount"] == 1
    assert desk["boards"][0]["statusCounts"]["band"] == 1

    pub = client.get(f"/api/public/board/{board_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["teacherName"] == "Sardor"
    assert body["statusCounts"]["band"] == 1
    assert body["meetings"][0]["title"] == "Ona bilan suhbat"

    deleted = client.delete(f"/api/meetings/{meeting_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/board/{board_code}")
    assert pub2.json()["meetingsCount"] == 0


def test_public_board_not_found() -> None:
    res = client.get("/api/public/board/XXXXXX")
    assert res.status_code == 404


def test_meetings_require_auth() -> None:
    res = client.post(
        "/api/meetings",
        json={
            "boardId": "x",
            "title": "Test",
            "kind": "umumiy",
            "meetDate": "2026-09-01",
            "meetTime": "15:00",
        },
    )
    assert res.status_code == 401
