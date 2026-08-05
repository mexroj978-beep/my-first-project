"""MONITORING API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from monitoring.server.main import app
from monitoring.server.store import Store, store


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
    assert res.json()["app"] == "MONITORING"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "turniket" in meta["kinds"]
    assert "kamera" in meta["kinds"]
    assert "internet" in meta["kinds"]
    assert "oshxona" in meta["kinds"]
    assert "transport" in meta["kinds"]
    assert "energiya" in meta["kinds"]
    assert "kritikal" in meta["levels"]
    assert "yuqori" in meta["levels"]
    assert "orta" in meta["levels"]
    assert "past" in meta["levels"]
    assert "axborot" in meta["levels"]
    assert "ochiq" in meta["statuses"]
    assert "kuzatuv" in meta["statuses"]
    assert "tekshiruv" in meta["statuses"]
    assert "bartaraf" in meta["statuses"]
    assert "yopiq" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert "bekor" in meta["statuses"]
    assert meta["demoBoardCode"] == "7AMNTR"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/board/7AMNTR")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["code"] == "7AMNTR"
    assert body["board"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["openCount"] >= 1
    assert "Asosiy darvoza turniket offline" in [
        e["title"] for e in body["entries"]
    ]
    assert "M-01/26" in [e["number"] for e in body["entries"]]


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
            "name": "12-son maktab monitoring jurnal",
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
            "number": "M-21/26",
            "title": "Kamera signal yo‘qoldi",
            "kind": "kamera",
            "level": "yuqori",
            "dueDate": "2026-09-01",
            "status": "kuzatuv",
            "scope": "Hovli zona A",
            "detail": "NVR kanal 4",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["number"] == "M-21/26"
    assert entry.json()["entry"]["dueDate"] == "2026-09-01"
    assert entry.json()["entry"]["kindLabel"] == "Kamera"
    assert entry.json()["entry"]["levelLabel"] == "Yuqori"
    assert entry.json()["entry"]["title"] == "Kamera signal yo‘qoldi"
    assert entry.json()["entry"]["isWatching"] is True
    assert entry.json()["entry"]["isActive"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "M-21/26",
            "title": "Boshqa",
            "kind": "turniket",
            "level": "orta",
            "dueDate": "2026-09-02",
            "scope": "GATE_IN_02",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "M-22/26",
            "title": "Test",
            "kind": "astronomiya",
            "level": "orta",
            "dueDate": "2026-09-02",
            "scope": "1-A",
        },
    )
    assert bad.status_code == 400

    bad_level = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "M-23/26",
            "title": "Test",
            "kind": "turniket",
            "level": "semestr",
            "dueDate": "2026-09-02",
            "scope": "1-A",
        },
    )
    assert bad_level.status_code == 400

    bad_date = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "M-24/26",
            "title": "Test",
            "kind": "turniket",
            "level": "orta",
            "dueDate": "2026-13-40",
            "scope": "1-A",
        },
    )
    assert bad_date.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "yopiq"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "yopiq"
    assert toggled.json()["entry"]["isClosed"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Dilshod"
    assert board_view["boards"][0]["entriesCount"] == 1
    assert board_view["boards"][0]["statusCounts"]["yopiq"] == 1

    pub = client.get(f"/api/public/board/{board_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["staffName"] == "Dilshod"
    assert body["statusCounts"]["yopiq"] == 1
    assert body["entries"][0]["title"] == "Kamera signal yo‘qoldi"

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
            "kind": "turniket",
            "level": "orta",
            "dueDate": "2026-08-01",
            "scope": "GATE_IN_01",
        },
    )
    assert res.status_code == 401
