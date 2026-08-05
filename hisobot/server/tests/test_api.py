"""HISOBOT API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from hisobot.server.main import app
from hisobot.server.store import Store, store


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
    assert res.json()["app"] == "HISOBOT"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "davomat" in meta["kinds"]
    assert "baho" in meta["kinds"]
    assert "kadr" in meta["kinds"]
    assert "moliyaviy" in meta["kinds"]
    assert "otaona" in meta["kinds"]
    assert "fan" in meta["kinds"]
    assert "kunlik" in meta["levels"]
    assert "haftalik" in meta["levels"]
    assert "oylik" in meta["levels"]
    assert "chorak" in meta["levels"]
    assert "yillik" in meta["levels"]
    assert "maxsus" in meta["levels"]
    assert "umumiy" in meta["levels"]
    assert "reja" in meta["statuses"]
    assert "yigish" in meta["statuses"]
    assert "tahlil" in meta["statuses"]
    assert "tekshiruv" in meta["statuses"]
    assert "tasdiq" in meta["statuses"]
    assert "yuborilgan" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoBoardCode"] == "7AHSBT"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/board/7AHSBT")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["code"] == "7AHSBT"
    assert body["board"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["plannedCount"] >= 1
    assert "Sentabr davomat tahlili" in [
        e["title"] for e in body["entries"]
    ]
    assert "H-01/26" in [e["number"] for e in body["entries"]]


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
            "name": "12-son maktab hisobot jurnal",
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
            "number": "H-21/26",
            "title": "Haftalik davomat snimkasi",
            "kind": "davomat",
            "level": "haftalik",
            "dueDate": "2026-09-01",
            "status": "yigish",
            "scope": "7-A",
            "detail": "Sababsiz qoldirishlar",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["number"] == "H-21/26"
    assert entry.json()["entry"]["dueDate"] == "2026-09-01"
    assert entry.json()["entry"]["kindLabel"] == "Davomat"
    assert entry.json()["entry"]["levelLabel"] == "Haftalik"
    assert entry.json()["entry"]["title"] == "Haftalik davomat snimkasi"
    assert entry.json()["entry"]["isCollecting"] is True
    assert entry.json()["entry"]["isOpen"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "H-21/26",
            "title": "Boshqa",
            "kind": "baho",
            "level": "oylik",
            "dueDate": "2026-09-02",
            "scope": "7-B",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "H-22/26",
            "title": "Test",
            "kind": "astronomiya",
            "level": "oylik",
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
            "number": "H-23/26",
            "title": "Test",
            "kind": "davomat",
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
            "number": "H-24/26",
            "title": "Test",
            "kind": "davomat",
            "level": "oylik",
            "dueDate": "2026-13-40",
            "scope": "1-A",
        },
    )
    assert bad_date.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "yuborilgan"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "yuborilgan"
    assert toggled.json()["entry"]["isSent"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Dilshod"
    assert board_view["boards"][0]["entriesCount"] == 1
    assert board_view["boards"][0]["statusCounts"]["yuborilgan"] == 1

    pub = client.get(f"/api/public/board/{board_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["staffName"] == "Dilshod"
    assert body["statusCounts"]["yuborilgan"] == 1
    assert body["entries"][0]["title"] == "Haftalik davomat snimkasi"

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
            "kind": "davomat",
            "level": "oylik",
            "dueDate": "2026-08-01",
            "scope": "1-A",
        },
    )
    assert res.status_code == 401
