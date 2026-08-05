"""TATIL API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from tatil.server.main import app
from tatil.server.store import Store, store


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
    assert res.json()["app"] == "TATIL"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "mehnat" in meta["kinds"]
    assert "kasallik" in meta["kinds"]
    assert "oquv" in meta["kinds"]
    assert "oilaviy" in meta["kinds"]
    assert "ijtimoiy" in meta["kinds"]
    assert "ariza" in meta["statuses"]
    assert "korib" in meta["statuses"]
    assert "tasdiqlandi" in meta["statuses"]
    assert "rad" in meta["statuses"]
    assert "tugadi" in meta["statuses"]
    assert meta["demoBoardCode"] == "7ATATL"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/board/7ATATL")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["code"] == "7ATATL"
    assert body["board"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["doneCount"] >= 1
    assert body["totalDays"] > 0
    assert "N. Yusupova" in [e["person"] for e in body["entries"]]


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
            "name": "12-son maktab ta’tili",
            "school": "12-son maktab",
            "term": "2025–2026 · yoz",
        },
    )
    assert created.status_code == 200
    board_id = created.json()["board"]["id"]
    board_code = created.json()["board"]["code"]
    assert created.json()["board"]["term"] == "2025–2026 · yoz"

    entry = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "person": "A. Nazarov",
            "role": "Direktor",
            "kind": "mehnat",
            "startDate": "2026-08-10",
            "endDate": "2026-08-19",
            "status": "korib",
            "detail": "Yozgi ta’til · 10 kun",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["startDate"] == "2026-08-10"
    assert entry.json()["entry"]["endDate"] == "2026-08-19"
    assert entry.json()["entry"]["days"] == 10
    assert entry.json()["entry"]["daysLabel"] == "10 kun"
    assert entry.json()["entry"]["kindLabel"] == "Mehnat ta’tili"
    assert entry.json()["entry"]["person"] == "A. Nazarov"
    assert entry.json()["entry"]["isReview"] is True
    assert entry.json()["entry"]["isActive"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "person": "A. Nazarov",
            "role": "Direktor",
            "kind": "mehnat",
            "startDate": "2026-08-10",
            "endDate": "2026-08-19",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "person": "Test",
            "kind": "astronomiya",
            "startDate": "2026-08-02",
            "endDate": "2026-08-03",
        },
    )
    assert bad.status_code == 400

    bad_date = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "person": "Test",
            "kind": "mehnat",
            "startDate": "2026-13-40",
            "endDate": "2026-08-03",
        },
    )
    assert bad_date.status_code == 400

    bad_range = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "person": "Test",
            "kind": "mehnat",
            "startDate": "2026-08-15",
            "endDate": "2026-08-10",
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
    assert body["entries"][0]["person"] == "A. Nazarov"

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
            "person": "Test",
            "kind": "mehnat",
            "startDate": "2026-08-01",
            "endDate": "2026-08-05",
        },
    )
    assert res.status_code == 401
