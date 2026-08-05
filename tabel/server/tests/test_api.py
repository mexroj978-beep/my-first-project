"""TABEL API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from tabel.server.main import app
from tabel.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.staff = fresh.staff
    store.boards = fresh.boards
    store.entries = fresh.entries
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "TABEL"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "dars" in meta["kinds"]
    assert "navbat" in meta["kinds"]
    assert "yigilish" in meta["kinds"]
    assert "maslahat" in meta["kinds"]
    assert "ekstra" in meta["kinds"]
    assert "reja" in meta["statuses"]
    assert "ishda" in meta["statuses"]
    assert "kechikdi" in meta["statuses"]
    assert "tugadi" in meta["statuses"]
    assert "tasdiqlandi" in meta["statuses"]
    assert meta["demoBoardCode"] == "7ATABL"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/board/7ATABL")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["code"] == "7ATABL"
    assert body["board"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["doneCount"] >= 1
    assert body["totalMinutes"] > 0
    assert "N. Yusupova" in [e["employee"] for e in body["entries"]]


def test_staff_flow_create_board_and_entry() -> None:
    reg = client.post(
        "/api/staff/register",
        json={"name": "Dilshod", "phone": "+998901112233"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/boards",
        headers=headers,
        json={
            "name": "12-son maktab tabeli",
            "school": "12-son maktab",
            "term": "2025–2026 · avgust",
        },
    )
    assert created.status_code == 200
    board_id = created.json()["board"]["id"]
    board_code = created.json()["board"]["code"]
    assert created.json()["board"]["term"] == "2025–2026 · avgust"

    entry = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "employee": "A. Nazarov",
            "role": "Direktor",
            "kind": "yigilish",
            "workDate": "2026-08-10",
            "startTime": "09:20",
            "endTime": "11:20",
            "status": "ishda",
            "detail": "Kengash · reja",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["startTime"] == "09:20"
    assert entry.json()["entry"]["endTime"] == "11:20"
    assert entry.json()["entry"]["minutes"] == 120
    assert entry.json()["entry"]["hoursLabel"] == "2 soat"
    assert entry.json()["entry"]["kindLabel"] == "Yig‘ilish"
    assert entry.json()["entry"]["employee"] == "A. Nazarov"
    assert entry.json()["entry"]["isWorking"] is True
    assert entry.json()["entry"]["isLive"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "employee": "A. Nazarov",
            "role": "Direktor",
            "kind": "yigilish",
            "workDate": "2026-08-10",
            "startTime": "09:20",
            "endTime": "11:20",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "employee": "Test",
            "kind": "astronomiya",
            "workDate": "2026-08-02",
            "startTime": "09:00",
            "endTime": "10:00",
        },
    )
    assert bad.status_code == 400

    bad_date = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "employee": "Test",
            "kind": "dars",
            "workDate": "2026-13-40",
            "startTime": "09:00",
            "endTime": "10:00",
        },
    )
    assert bad_date.status_code == 400

    bad_time = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "employee": "Test",
            "kind": "dars",
            "workDate": "2026-08-03",
            "startTime": "25:99",
            "endTime": "10:00",
        },
    )
    assert bad_time.status_code == 400

    bad_range = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "employee": "Test",
            "kind": "dars",
            "workDate": "2026-08-03",
            "startTime": "15:00",
            "endTime": "10:00",
        },
    )
    assert bad_range.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "tasdiqlandi"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "tasdiqlandi"
    assert toggled.json()["entry"]["isApproved"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Dilshod"
    assert board_view["boards"][0]["entriesCount"] == 1
    assert board_view["boards"][0]["statusCounts"]["tasdiqlandi"] == 1

    pub = client.get(f"/api/public/board/{board_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["staffName"] == "Dilshod"
    assert body["statusCounts"]["tasdiqlandi"] == 1
    assert body["entries"][0]["employee"] == "A. Nazarov"

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/board/{board_code}")
    assert pub2.json()["entriesCount"] == 0


def test_public_board_not_found() -> None:
    res = client.get("/api/public/board/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "boardId": "x",
            "employee": "Test",
            "kind": "dars",
            "workDate": "2026-08-01",
            "startTime": "10:00",
            "endTime": "12:00",
        },
    )
    assert res.status_code == 401
