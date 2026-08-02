"""MUKOFOT API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from mukofot.server.main import app
from mukofot.server.store import Store, store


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
    assert res.json()["app"] == "MUKOFOT"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "yorliq" in meta["kinds"]
    assert "medal" in meta["kinds"]
    assert "tasdiqlangan" in meta["statuses"]
    assert "topshirildi" in meta["statuses"]
    assert meta["demoOfficeCode"] == "7AMKFT"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/office/7AMKFT")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7AMKFT"
    assert body["office"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["confirmedCount"] >= 1
    assert "Eng yaxshi o‘quvchi" in [e["title"] for e in body["entries"]]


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
            "name": "12-son mukofot idorasi",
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
            "title": "Faxriy yorliq",
            "kind": "yorliq",
            "recipient": "Malika Sobirova",
            "awardDate": "2026-09-01",
            "awardTime": "16:15",
            "className": "8-B",
            "status": "tasdiqlangan",
            "detail": "Akt zal",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["awardTime"] == "16:15"
    assert entry.json()["entry"]["kindLabel"] == "Yorliq"
    assert entry.json()["entry"]["isConfirmed"] is True
    assert entry.json()["entry"]["isUpcoming"] is True

    # Duplicate title+class+date+time rejected
    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Faxriy yorliq",
            "kind": "yorliq",
            "recipient": "Malika Sobirova",
            "awardDate": "2026-09-01",
            "awardTime": "16:15",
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
            "recipient": "Test",
            "awardDate": "2026-09-02",
            "awardTime": "09:00",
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
            "kind": "medal",
            "recipient": "Test",
            "awardDate": "2026-13-40",
            "awardTime": "09:00",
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
            "kind": "diplom",
            "recipient": "Test",
            "awardDate": "2026-09-03",
            "awardTime": "25:99",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "topshirildi"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "topshirildi"
    assert toggled.json()["entry"]["isAwarded"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Sardor"
    assert office_view["offices"][0]["entriesCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["topshirildi"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Sardor"
    assert body["statusCounts"]["topshirildi"] == 1
    assert body["entries"][0]["title"] == "Faxriy yorliq"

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
            "kind": "yorliq",
            "recipient": "Test",
            "awardDate": "2026-09-01",
            "awardTime": "10:00",
        },
    )
    assert res.status_code == 401
