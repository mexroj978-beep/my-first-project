"""TOLOV API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from tolov.server.main import app
from tolov.server.store import Store, store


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
    assert res.json()["app"] == "TOLOV"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "kontrakt" in meta["kinds"]
    assert "ovqat" in meta["kinds"]
    assert "kutilmoqda" in meta["statuses"]
    assert "tolangan" in meta["statuses"]
    assert meta["demoOfficeCode"] == "7ATLOV"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/office/7ATLOV")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7ATLOV"
    assert body["office"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["paidCount"] >= 1
    assert "Sentabr kontrakti" in [e["title"] for e in body["entries"]]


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
            "name": "12-son to‘lovlar",
            "school": "12-son maktab",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    office_id = created.json()["office"]["id"]
    office_code = created.json()["office"]["code"]
    assert created.json()["office"]["term"] == "2025–2026"

    entry = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Oktyabr kontrakti",
            "kind": "kontrakt",
            "applicant": "Aliyev Sardor",
            "requestDate": "2026-10-10",
            "requestTime": "18:00",
            "className": "7-A",
            "status": "kutilmoqda",
            "detail": "1 200 000 so‘m",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["requestTime"] == "18:00"
    assert entry.json()["entry"]["kindLabel"] == "Kontrakt"
    assert entry.json()["entry"]["applicant"] == "Aliyev Sardor"
    assert entry.json()["entry"]["isPending"] is True
    assert entry.json()["entry"]["isActive"] is True

    # Duplicate title+class+date+time rejected
    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Oktyabr kontrakti",
            "kind": "kontrakt",
            "applicant": "Aliyev Sardor",
            "requestDate": "2026-10-10",
            "requestTime": "18:00",
            "className": "7-A",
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
            "applicant": "Test",
            "requestDate": "2026-09-02",
            "requestTime": "09:00",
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
            "kind": "ovqat",
            "applicant": "Test",
            "requestDate": "2026-13-40",
            "requestTime": "09:00",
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
            "kind": "transport",
            "applicant": "Test",
            "requestDate": "2026-09-03",
            "requestTime": "25:99",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "tolangan"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "tolangan"
    assert toggled.json()["entry"]["isPaid"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Sardor"
    assert office_view["offices"][0]["entriesCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["tolangan"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Sardor"
    assert body["statusCounts"]["tolangan"] == 1
    assert body["entries"][0]["title"] == "Oktyabr kontrakti"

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
            "kind": "kontrakt",
            "applicant": "Test",
            "requestDate": "2026-09-01",
            "requestTime": "10:00",
        },
    )
    assert res.status_code == 401
