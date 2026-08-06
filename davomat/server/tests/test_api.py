"""DAVOMAT API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from davomat.server.main import app
from davomat.server.store import Store, store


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
    assert res.json()["app"] == "DAVOMAT"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "dars" in meta["kinds"]
    assert "turniket" in meta["kinds"]
    assert "tadbir" in meta["kinds"]
    assert "ekskursiya" in meta["kinds"]
    assert "sport" in meta["kinds"]
    assert "amaliyot" in meta["kinds"]
    assert "1_soat" in meta["levels"]
    assert "2_soat" in meta["levels"]
    assert "kunlik" in meta["levels"]
    assert "keldi" in meta["statuses"]
    assert "kechikdi" in meta["statuses"]
    assert "sababli" in meta["statuses"]
    assert "sababsiz" in meta["statuses"]
    assert "chiqib_ketdi" in meta["statuses"]
    assert "tasdiqlandi" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoBoardCode"] == "7ADVMT"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/board/7ADVMT")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["code"] == "7ADVMT"
    assert body["board"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["presentCount"] >= 1
    assert "Matematika 1-soat" in [e["title"] for e in body["entries"]]
    assert "D-01/26" in [e["number"] for e in body["entries"]]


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
            "name": "8-B elektron davomat",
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
            "number": "D-21/26",
            "title": "Fizika 2-soat",
            "kind": "dars",
            "level": "2_soat",
            "dueDate": "2026-09-01",
            "status": "kechikdi",
            "scope": "Rasulov Aziz · 8-B",
            "detail": "10 daqiqa kechikish",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["number"] == "D-21/26"
    assert entry.json()["entry"]["dueDate"] == "2026-09-01"
    assert entry.json()["entry"]["kindLabel"] == "Dars"
    assert entry.json()["entry"]["levelLabel"] == "2-soat"
    assert entry.json()["entry"]["title"] == "Fizika 2-soat"
    assert entry.json()["entry"]["isLate"] is True
    assert entry.json()["entry"]["isActive"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "D-21/26",
            "title": "Boshqa",
            "kind": "turniket",
            "level": "kunlik",
            "dueDate": "2026-09-02",
            "scope": "Test · 8-B",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "D-22/26",
            "title": "Test",
            "kind": "astronomiya",
            "level": "1_soat",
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
            "number": "D-23/26",
            "title": "Test",
            "kind": "dars",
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
            "number": "D-24/26",
            "title": "Test",
            "kind": "dars",
            "level": "1_soat",
            "dueDate": "2026-13-40",
            "scope": "1-A",
        },
    )
    assert bad_date.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "tasdiqlandi"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "tasdiqlandi"
    assert toggled.json()["entry"]["isConfirmed"] is True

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
    assert body["entries"][0]["title"] == "Fizika 2-soat"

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
            "kind": "dars",
            "level": "1_soat",
            "dueDate": "2026-08-01",
            "scope": "7-A",
        },
    )
    assert res.status_code == 401
