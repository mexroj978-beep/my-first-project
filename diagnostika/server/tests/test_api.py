"""DIAGNOSTIKA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from diagnostika.server.main import app
from diagnostika.server.store import Store, store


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
    assert res.json()["app"] == "DIAGNOSTIKA"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "kirish" in meta["kinds"]
    assert "oraliq" in meta["kinds"]
    assert "yakuniy" in meta["kinds"]
    assert "individual" in meta["kinds"]
    assert "monitoring" in meta["kinds"]
    assert "korreksiya" in meta["kinds"]
    assert "oqish" in meta["levels"]
    assert "yozuv" in meta["levels"]
    assert "hisob" in meta["levels"]
    assert "nutq" in meta["levels"]
    assert "fan" in meta["levels"]
    assert "xulq" in meta["levels"]
    assert "umumiy" in meta["levels"]
    assert "reja" in meta["statuses"]
    assert "otkazildi" in meta["statuses"]
    assert "tahlil" in meta["statuses"]
    assert "tavsiya" in meta["statuses"]
    assert "yakun" in meta["statuses"]
    assert "kechikkan" in meta["statuses"]
    assert "bekor" in meta["statuses"]
    assert meta["demoBoardCode"] == "7ADIAG"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/board/7ADIAG")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["code"] == "7ADIAG"
    assert body["board"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["draftCount"] >= 1
    assert "Boshlang‘ich o‘qish diagnostikasi" in [
        e["title"] for e in body["entries"]
    ]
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
            "name": "12-son maktab diagnostika jurnal",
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
            "title": "Matematika kirish diagnostikasi",
            "kind": "kirish",
            "level": "hisob",
            "dueDate": "2026-09-01",
            "status": "otkazildi",
            "scope": "7-A sinf",
            "detail": "Asosiy arifmetika",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["number"] == "D-21/26"
    assert entry.json()["entry"]["dueDate"] == "2026-09-01"
    assert entry.json()["entry"]["kindLabel"] == "Kirish"
    assert entry.json()["entry"]["levelLabel"] == "Hisob"
    assert entry.json()["entry"]["title"] == "Matematika kirish diagnostikasi"
    assert entry.json()["entry"]["isHeld"] is True
    assert entry.json()["entry"]["isOpen"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "D-21/26",
            "title": "Boshqa",
            "kind": "oraliq",
            "level": "oqish",
            "dueDate": "2026-09-02",
            "scope": "7-B sinf",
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
            "level": "oqish",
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
            "kind": "kirish",
            "level": "magistr",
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
            "kind": "kirish",
            "level": "oqish",
            "dueDate": "2026-13-40",
            "scope": "1-A",
        },
    )
    assert bad_date.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "yakun"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "yakun"
    assert toggled.json()["entry"]["isDone"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Dilshod"
    assert board_view["boards"][0]["entriesCount"] == 1
    assert board_view["boards"][0]["statusCounts"]["yakun"] == 1

    pub = client.get(f"/api/public/board/{board_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["staffName"] == "Dilshod"
    assert body["statusCounts"]["yakun"] == 1
    assert body["entries"][0]["title"] == "Matematika kirish diagnostikasi"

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
            "kind": "kirish",
            "level": "oqish",
            "dueDate": "2026-08-01",
            "scope": "1-A",
        },
    )
    assert res.status_code == 401
