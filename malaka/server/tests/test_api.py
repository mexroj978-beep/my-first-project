"""MALAKA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from malaka.server.main import app
from malaka.server.store import Store, store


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
    assert res.json()["app"] == "MALAKA"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "kurs" in meta["kinds"]
    assert "seminar" in meta["kinds"]
    assert "vebinar" in meta["kinds"]
    assert "sertifikat" in meta["kinds"]
    assert "amaliyot" in meta["kinds"]
    assert "mentorlik" in meta["kinds"]
    assert "maktab" in meta["levels"]
    assert "tuman" in meta["levels"]
    assert "viloyat" in meta["levels"]
    assert "respublika" in meta["levels"]
    assert "xalqaro" in meta["levels"]
    assert "loyiha" in meta["statuses"]
    assert "tasdiq" in meta["statuses"]
    assert "ijro" in meta["statuses"]
    assert "yakun" in meta["statuses"]
    assert "kechikkan" in meta["statuses"]
    assert "bekor" in meta["statuses"]
    assert meta["demoBoardCode"] == "7AMLKA"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/board/7AMLKA")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["code"] == "7AMLKA"
    assert body["board"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["draftCount"] >= 1
    assert "Zamonaviy pedagogika asoslari" in [e["title"] for e in body["entries"]]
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
            "name": "12-son maktab malaka reja",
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
            "title": "Differensial ta’lim kursi",
            "kind": "kurs",
            "level": "viloyat",
            "dueDate": "2026-09-01",
            "status": "tasdiq",
            "hours": "48 soat",
            "detail": "O‘rta sinf o‘qituvchilari",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["number"] == "M-21/26"
    assert entry.json()["entry"]["dueDate"] == "2026-09-01"
    assert entry.json()["entry"]["kindLabel"] == "Kurs"
    assert entry.json()["entry"]["levelLabel"] == "Viloyat"
    assert entry.json()["entry"]["title"] == "Differensial ta’lim kursi"
    assert entry.json()["entry"]["isApproved"] is True
    assert entry.json()["entry"]["isOpen"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "M-21/26",
            "title": "Boshqa",
            "kind": "seminar",
            "level": "maktab",
            "dueDate": "2026-09-02",
            "hours": "10 soat",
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
            "level": "maktab",
            "dueDate": "2026-09-02",
            "hours": "10",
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
            "kind": "kurs",
            "level": "magistr",
            "dueDate": "2026-09-02",
            "hours": "10",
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
            "kind": "kurs",
            "level": "maktab",
            "dueDate": "2026-13-40",
            "hours": "10",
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
    assert body["entries"][0]["title"] == "Differensial ta’lim kursi"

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
            "kind": "kurs",
            "level": "maktab",
            "dueDate": "2026-08-01",
            "hours": "10",
        },
    )
    assert res.status_code == 401
