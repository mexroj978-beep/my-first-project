"""ELON API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from elon.server.main import app
from elon.server.store import Store, store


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
    assert res.json()["app"] == "ELON"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "umumiy" in meta["kinds"]
    assert "darslar" in meta["kinds"]
    assert "tadbir" in meta["kinds"]
    assert "sport" in meta["kinds"]
    assert "otaona" in meta["kinds"]
    assert "favqulodda" in meta["kinds"]
    assert "hammaga" in meta["levels"]
    assert "oquvchilar" in meta["levels"]
    assert "oqituvchilar" in meta["levels"]
    assert "qoralama" in meta["statuses"]
    assert "elon_qilindi" in meta["statuses"]
    assert "pin" in meta["statuses"]
    assert "yangilandi" in meta["statuses"]
    assert "muddati_otgan" in meta["statuses"]
    assert "bekor" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoBoardCode"] == "7AELON"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/board/7AELON")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["code"] == "7AELON"
    assert body["board"]["school"] == "1-son maktab"
    # Public view hides drafts
    assert all(e["status"] != "qoralama" for e in body["entries"])
    assert body["entriesCount"] >= 4
    assert body["pinnedCount"] >= 1
    assert "Yangi o‘quv yili ochilishi" in [e["title"] for e in body["entries"]]
    assert "E-01/26" in [e["number"] for e in body["entries"]]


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
            "name": "12-son e’lonlari",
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
            "number": "E-21/26",
            "title": "Kitoblar yarmarkasi",
            "kind": "tadbir",
            "level": "hammaga",
            "dueDate": "2026-09-01",
            "status": "elon_qilindi",
            "scope": "Barcha sinflar",
            "detail": "Kutubxona, soat 14:00",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["number"] == "E-21/26"
    assert entry.json()["entry"]["dueDate"] == "2026-09-01"
    assert entry.json()["entry"]["kindLabel"] == "Tadbir"
    assert entry.json()["entry"]["levelLabel"] == "Hammaga"
    assert entry.json()["entry"]["title"] == "Kitoblar yarmarkasi"
    assert entry.json()["entry"]["isPublished"] is True
    assert entry.json()["entry"]["isActive"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "E-21/26",
            "title": "Boshqa",
            "kind": "sport",
            "level": "oquvchilar",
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
            "number": "E-22/26",
            "title": "Test",
            "kind": "astronomiya",
            "level": "hammaga",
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
            "number": "E-23/26",
            "title": "Test",
            "kind": "umumiy",
            "level": "geografiya",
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
            "number": "E-24/26",
            "title": "Test",
            "kind": "umumiy",
            "level": "hammaga",
            "dueDate": "2026-13-40",
            "scope": "1-A",
        },
    )
    assert bad_date.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "pin"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "pin"
    assert toggled.json()["entry"]["isPinned"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Dilshod"
    assert board_view["boards"][0]["entriesCount"] == 1
    assert board_view["boards"][0]["statusCounts"]["pin"] == 1

    pub = client.get(f"/api/public/board/{board_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["staffName"] == "Dilshod"
    assert body["statusCounts"]["pin"] == 1
    assert body["entries"][0]["title"] == "Kitoblar yarmarkasi"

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
            "kind": "umumiy",
            "level": "hammaga",
            "dueDate": "2026-08-01",
            "scope": "7-A",
        },
    )
    assert res.status_code == 401
