"""SHARTNOMA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from shartnoma.server.main import app
from shartnoma.server.store import Store, store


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
    assert res.json()["app"] == "SHARTNOMA"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "mehnat" in meta["kinds"]
    assert "otaona" in meta["kinds"]
    assert "oquv" in meta["kinds"]
    assert "ijara" in meta["kinds"]
    assert "xizmat" in meta["kinds"]
    assert "hamkorlik" in meta["kinds"]
    assert "loyiha" in meta["statuses"]
    assert "kelishuv" in meta["statuses"]
    assert "imzolandi" in meta["statuses"]
    assert "amalda" in meta["statuses"]
    assert "tugagan" in meta["statuses"]
    assert "bekor" in meta["statuses"]
    assert meta["demoBoardCode"] == "7ASHRT"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/board/7ASHRT")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["code"] == "7ASHRT"
    assert body["board"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["draftCount"] >= 1
    assert "N. Yusupova" in [e["party"] for e in body["entries"]]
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
            "name": "12-son maktab shartnomalari",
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
            "party": "A. Nazarov",
            "role": "Direktor",
            "kind": "mehnat",
            "signedDate": "2026-08-10",
            "endDate": "2027-08-10",
            "status": "imzolandi",
            "amount": "6 000 000 so‘m/oy",
            "detail": "Mehnat shartnomasi · 1,0 stavka",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["number"] == "M-21/26"
    assert entry.json()["entry"]["signedDate"] == "2026-08-10"
    assert entry.json()["entry"]["endDate"] == "2027-08-10"
    assert entry.json()["entry"]["kindLabel"] == "Mehnat"
    assert entry.json()["entry"]["party"] == "A. Nazarov"
    assert entry.json()["entry"]["isSigned"] is True
    assert entry.json()["entry"]["isOpen"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "M-21/26",
            "party": "Boshqa",
            "kind": "otaona",
            "signedDate": "2026-08-11",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "M-22/26",
            "party": "Test",
            "kind": "astronomiya",
            "signedDate": "2026-08-02",
        },
    )
    assert bad.status_code == 400

    bad_date = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "M-23/26",
            "party": "Test",
            "kind": "mehnat",
            "signedDate": "2026-13-40",
        },
    )
    assert bad_date.status_code == 400

    bad_end = client.post(
        "/api/entries",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "M-24/26",
            "party": "Test",
            "kind": "mehnat",
            "signedDate": "2026-08-10",
            "endDate": "2026-08-01",
        },
    )
    assert bad_end.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "amalda"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "amalda"
    assert toggled.json()["entry"]["isActive"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Dilshod"
    assert board_view["boards"][0]["entriesCount"] == 1
    assert board_view["boards"][0]["statusCounts"]["amalda"] == 1

    pub = client.get(f"/api/public/board/{board_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["staffName"] == "Dilshod"
    assert body["statusCounts"]["amalda"] == 1
    assert body["entries"][0]["party"] == "A. Nazarov"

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
            "party": "Test",
            "kind": "mehnat",
            "signedDate": "2026-08-01",
        },
    )
    assert res.status_code == 401
