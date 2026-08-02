"""SPORT API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from sport.server.main import app
from sport.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.staff = fresh.staff
    store.offices = fresh.offices
    store.entries = fresh.entries
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "SPORT"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "futbol" in meta["kinds"]
    assert "basketbol" in meta["kinds"]
    assert "tasdiqlangan" in meta["statuses"]
    assert meta["demoOfficeCode"] == "7ASPRT"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/office/7ASPRT")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7ASPRT"
    assert body["office"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["confirmedCount"] >= 1
    assert "Sinfaroq futbol" in [e["title"] for e in body["entries"]]


def test_staff_flow_create_office_and_entry() -> None:
    reg = client.post(
        "/api/staff/register",
        json={"name": "Sardor", "phone": "+998901112233"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/offices",
        headers=headers,
        json={
            "name": "12-son sport idorasi",
            "school": "12-son maktab",
            "term": "Kuz",
        },
    )
    assert created.status_code == 200
    office_id = created.json()["office"]["id"]
    office_code = created.json()["office"]["code"]
    assert created.json()["office"]["term"] == "Kuz"

    entry = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Futbol final",
            "kind": "futbol",
            "coach": "Malika Sobirova",
            "matchDate": "2026-09-01",
            "matchTime": "16:15",
            "className": "8-B",
            "status": "tasdiqlangan",
            "detail": "Asosiy maydon",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["matchTime"] == "16:15"
    assert entry.json()["entry"]["kindLabel"] == "Futbol"
    assert entry.json()["entry"]["isConfirmed"] is True
    assert entry.json()["entry"]["isUpcoming"] is True

    # Duplicate title+class+date+time rejected
    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Futbol final",
            "kind": "futbol",
            "coach": "Malika Sobirova",
            "matchDate": "2026-09-01",
            "matchTime": "16:15",
            "className": "8-B",
        },
    )
    assert dup.status_code == 400

    # Invalid kind
    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Noma’lum",
            "kind": "kemalar",
            "coach": "Test",
            "matchDate": "2026-09-02",
            "matchTime": "09:00",
        },
    )
    assert bad.status_code == 400

    # Invalid date
    bad_date = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Sana xato",
            "kind": "basketbol",
            "coach": "Test",
            "matchDate": "2026-13-40",
            "matchTime": "09:00",
        },
    )
    assert bad_date.status_code == 400

    # Invalid time
    bad_time = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Vaqt xato",
            "kind": "voleybol",
            "coach": "Test",
            "matchDate": "2026-09-03",
            "matchTime": "25:99",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "oynaildi"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "oynaildi"
    assert toggled.json()["entry"]["isPlayed"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Sardor"
    assert office_view["offices"][0]["entriesCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["oynaildi"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Sardor"
    assert body["statusCounts"]["oynaildi"] == 1
    assert body["entries"][0]["title"] == "Futbol final"

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/office/{office_code}")
    assert pub2.json()["entriesCount"] == 0


def test_public_office_not_found() -> None:
    res = client.get("/api/public/office/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "officeId": "x",
            "title": "Test",
            "kind": "futbol",
            "coach": "Test",
            "matchDate": "2026-09-01",
            "matchTime": "10:00",
        },
    )
    assert res.status_code == 401
