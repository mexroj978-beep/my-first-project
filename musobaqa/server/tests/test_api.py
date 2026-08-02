"""MUSOBAQA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from musobaqa.server.main import app
from musobaqa.server.store import Store, store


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
    assert res.json()["app"] == "MUSOBAQA"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "matematika" in meta["subjects"]
    assert "sport" in meta["subjects"]
    assert "tuman" in meta["levels"]
    assert meta["demoOfficeCode"] == "7AMSBQ"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/office/7AMSBQ")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7AMSBQ"
    assert body["office"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["openCount"] >= 1
    assert body["activeCount"] >= 1
    assert "Aziza Karimova" in [e["studentName"] for e in body["entries"]]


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
            "name": "12-son musobaqa markazi",
            "school": "12-son maktab",
            "term": "Bahor",
        },
    )
    assert created.status_code == 200
    office_id = created.json()["office"]["id"]
    office_code = created.json()["office"]["code"]
    assert created.json()["office"]["term"] == "Bahor"

    entry = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Matematika olimpiadasi",
            "studentName": "Laylo Sobirova",
            "className": "7-A",
            "contestDate": "2026-09-01",
            "contestTime": "08:15",
            "subject": "matematika",
            "level": "tuman",
            "status": "rejalashtirilgan",
            "place": "Tuman zali",
            "result": "",
            "detail": "1-bosqich",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["contestDate"] == "2026-09-01"
    assert entry.json()["entry"]["contestTime"] == "08:15"
    assert entry.json()["entry"]["subjectLabel"] == "Matematika"
    assert entry.json()["entry"]["levelLabel"] == "Tuman"
    assert entry.json()["entry"]["isOpen"] is True
    assert entry.json()["entry"]["isActive"] is False
    assert entry.json()["entry"]["isMid"] is True

    # Duplicate student+title+date+time rejected
    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Matematika olimpiadasi",
            "studentName": "Laylo Sobirova",
            "className": "7-A",
            "contestDate": "2026-09-01",
            "contestTime": "08:15",
            "subject": "matematika",
        },
    )
    assert dup.status_code == 400

    # Invalid subject
    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Boshqa",
            "studentName": "Boshqa",
            "className": "8-A",
            "contestDate": "2026-09-02",
            "contestTime": "10:00",
            "subject": "kimyo",
        },
    )
    assert bad.status_code == 400

    # Invalid level
    bad_level = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Daraja xato",
            "studentName": "Daraja xato",
            "className": "8-A",
            "contestDate": "2026-09-02",
            "contestTime": "10:30",
            "subject": "matematika",
            "level": "mahalla",
        },
    )
    assert bad_level.status_code == 400

    # Invalid date
    bad_date = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Sana xato",
            "studentName": "Sana xato",
            "className": "8-A",
            "contestDate": "32-13-2026",
            "contestTime": "10:00",
            "subject": "matematika",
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
            "studentName": "Vaqt xato",
            "className": "8-A",
            "contestDate": "2026-09-03",
            "contestTime": "25:99",
            "subject": "matematika",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "ishtirok"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "ishtirok"
    assert toggled.json()["entry"]["isActive"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Sardor"
    assert office_view["offices"][0]["entriesCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["ishtirok"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Sardor"
    assert body["statusCounts"]["ishtirok"] == 1
    assert body["entries"][0]["studentName"] == "Laylo Sobirova"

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
            "studentName": "Test",
            "className": "7-A",
            "contestDate": "2026-09-01",
        },
    )
    assert res.status_code == 401
