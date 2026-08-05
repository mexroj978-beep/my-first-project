"""BUDJET API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from budjet.server.main import app
from budjet.server.store import Store, store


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
    assert res.json()["app"] == "BUDJET"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "maosh" in meta["kinds"]
    assert "kommunal" in meta["kinds"]
    assert "tamir" in meta["kinds"]
    assert "oziq" in meta["kinds"]
    assert "jihoz" in meta["kinds"]
    assert "tadbir" in meta["kinds"]
    assert "transport" in meta["kinds"]
    assert "byudjet" in meta["funds"]
    assert "homiy" in meta["funds"]
    assert "reja" in meta["statuses"]
    assert "tasdiq" in meta["statuses"]
    assert "tolovda" in meta["statuses"]
    assert "tolandi" in meta["statuses"]
    assert "kechikkan" in meta["statuses"]
    assert "bekor" in meta["statuses"]
    assert meta["demoBoardCode"] == "7ABDJT"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/board/7ABDJT")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["code"] == "7ABDJT"
    assert body["board"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["plannedCount"] >= 1
    assert "O‘qituvchilar oylik fondi" in [e["title"] for e in body["entries"]]
    assert "B-01/26" in [e["number"] for e in body["entries"]]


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
            "name": "12-son maktab byudjeti",
            "school": "12-son maktab",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    board_id = created.json()["board"]["id"]
    board_code = created.json()["board"]["code"]
    assert created.json()["board"]["term"] == "2025–2026"

    entry = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "B-21/26",
            "title": "Yangi kitoblar",
            "kind": "boshqa",
            "fund": "homiy",
            "dueDate": "2026-09-01",
            "status": "tasdiq",
            "amount": "2 500 000 so‘m",
            "detail": "Kutubxona to‘ldirish",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["number"] == "B-21/26"
    assert entry.json()["entry"]["dueDate"] == "2026-09-01"
    assert entry.json()["entry"]["kindLabel"] == "Boshqa"
    assert entry.json()["entry"]["fundLabel"] == "Homiy"
    assert entry.json()["entry"]["title"] == "Yangi kitoblar"
    assert entry.json()["entry"]["isApproved"] is True
    assert entry.json()["entry"]["isOpen"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "B-21/26",
            "title": "Boshqa",
            "kind": "maosh",
            "fund": "byudjet",
            "dueDate": "2026-09-02",
            "amount": "1 000 000 so‘m",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "B-22/26",
            "title": "Test",
            "kind": "astronomiya",
            "fund": "byudjet",
            "dueDate": "2026-09-02",
            "amount": "100",
        },
    )
    assert bad.status_code == 400

    bad_fund = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "B-23/26",
            "title": "Test",
            "kind": "maosh",
            "fund": "kripto",
            "dueDate": "2026-09-02",
            "amount": "100",
        },
    )
    assert bad_fund.status_code == 400

    bad_date = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "B-24/26",
            "title": "Test",
            "kind": "maosh",
            "fund": "byudjet",
            "dueDate": "2026-13-40",
            "amount": "100",
        },
    )
    assert bad_date.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "tolandi"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "tolandi"
    assert toggled.json()["entry"]["isPaid"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Dilshod"
    assert board_view["boards"][0]["entriesCount"] == 1
    assert board_view["boards"][0]["statusCounts"]["tolandi"] == 1

    pub = client.get(f"/api/public/board/{board_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["staffName"] == "Dilshod"
    assert body["statusCounts"]["tolandi"] == 1
    assert body["entries"][0]["title"] == "Yangi kitoblar"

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
            "number": "1-s",
            "title": "Test",
            "kind": "maosh",
            "fund": "byudjet",
            "dueDate": "2026-08-01",
            "amount": "100",
        },
    )
    assert res.status_code == 401
