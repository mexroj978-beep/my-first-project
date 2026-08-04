"""MENTOR API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from mentor.server.main import app
from mentor.server.store import Store, store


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
    assert res.json()["app"] == "MENTOR"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "matematika" in meta["kinds"]
    assert "til" in meta["kinds"]
    assert "fan" in meta["kinds"]
    assert "kasb" in meta["kinds"]
    assert "psixologiya" in meta["kinds"]
    assert "olib_borilmoqda" in meta["statuses"]
    assert "tasdiqlangan" in meta["statuses"]
    assert "yakunlangan" in meta["statuses"]
    assert meta["demoOfficeCode"] == "7AMENT"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/office/7AMENT")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7AMENT"
    assert body["office"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["runningCount"] >= 1
    assert "Algebra mustahkamlash" in [e["title"] for e in body["entries"]]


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
            "name": "12-son mentorlik",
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
            "title": "Geometriya mashq",
            "kind": "matematika",
            "applicant": "Sardor Aliyev",
            "requestDate": "2026-10-10",
            "requestTime": "16:00",
            "className": "10-A",
            "status": "olib_borilmoqda",
            "detail": "Xona 14",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["requestTime"] == "16:00"
    assert entry.json()["entry"]["kindLabel"] == "Matematika"
    assert entry.json()["entry"]["applicant"] == "Sardor Aliyev"
    assert entry.json()["entry"]["isRunning"] is True
    assert entry.json()["entry"]["isLive"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Geometriya mashq",
            "kind": "matematika",
            "applicant": "Sardor Aliyev",
            "requestDate": "2026-10-10",
            "requestTime": "16:00",
            "className": "10-A",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Noma’lum",
            "kind": "astronomiya",
            "applicant": "Test",
            "requestDate": "2026-09-02",
            "requestTime": "09:00",
        },
    )
    assert bad.status_code == 400

    bad_date = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Sana xato",
            "kind": "til",
            "applicant": "Test",
            "requestDate": "2026-13-40",
            "requestTime": "09:00",
        },
    )
    assert bad_date.status_code == 400

    bad_time = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Vaqt xato",
            "kind": "fan",
            "applicant": "Test",
            "requestDate": "2026-09-03",
            "requestTime": "25:99",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "yakunlangan"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "yakunlangan"
    assert toggled.json()["entry"]["isDone"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Sardor"
    assert office_view["offices"][0]["entriesCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["yakunlangan"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Sardor"
    assert body["statusCounts"]["yakunlangan"] == 1
    assert body["entries"][0]["title"] == "Geometriya mashq"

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
            "kind": "matematika",
            "applicant": "Test",
            "requestDate": "2026-09-01",
            "requestTime": "10:00",
        },
    )
    assert res.status_code == 401
