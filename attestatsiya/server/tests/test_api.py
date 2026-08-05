"""ATTESTATSIYA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from attestatsiya.server.main import app
from attestatsiya.server.store import Store, store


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
    assert res.json()["app"] == "ATTESTATSIYA"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "baho" in meta["kinds"]
    assert "otish" in meta["kinds"]
    assert "qayta" in meta["kinds"]
    assert "sertifikat" in meta["kinds"]
    assert "tavsiya" in meta["kinds"]
    assert "tasdiq" in meta["statuses"]
    assert "qoralama" in meta["statuses"]
    assert "tayyor" in meta["statuses"]
    assert "berildi" in meta["statuses"]
    assert meta["demoOfficeCode"] == "7AATST"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/office/7AATST")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7AATST"
    assert body["office"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["readyCount"] >= 1
    assert "Matematika — yillik 5" in [
        e["title"] for e in body["entries"]
    ]


def test_staff_flow_create_office_and_entry() -> None:
    reg = client.post(
        "/api/staff/register",
        json={"name": "Dilshod", "phone": "+998901112233"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/offices",
        headers=headers,
        json={
            "name": "8-B yillik attestatsiya",
            "school": "12-son maktab",
            "term": "2025–2026 · yakuniy",
        },
    )
    assert created.status_code == 200
    office_id = created.json()["office"]["id"]
    office_code = created.json()["office"]["code"]
    assert created.json()["office"]["term"] == "2025–2026 · yakuniy"

    entry = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Fizika — yillik 4",
            "kind": "baho",
            "applicant": "O‘qituvchi · A. Nazarov",
            "requestDate": "2026-08-10",
            "requestTime": "09:20",
            "className": "8-B",
            "status": "tayyor",
            "detail": "Choraklar: 4, 4, 3, 5",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["requestTime"] == "09:20"
    assert entry.json()["entry"]["kindLabel"] == "Fan bahosi"
    assert entry.json()["entry"]["applicant"] == "O‘qituvchi · A. Nazarov"
    assert entry.json()["entry"]["isReady"] is True
    assert entry.json()["entry"]["isLive"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Fizika — yillik 4",
            "kind": "baho",
            "applicant": "O‘qituvchi · A. Nazarov",
            "requestDate": "2026-08-10",
            "requestTime": "09:20",
            "className": "8-B",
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
            "requestDate": "2026-08-02",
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
            "kind": "baho",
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
            "kind": "otish",
            "applicant": "Test",
            "requestDate": "2026-08-03",
            "requestTime": "25:99",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "berildi"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "berildi"
    assert toggled.json()["entry"]["isIssued"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Dilshod"
    assert office_view["offices"][0]["entriesCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["berildi"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Dilshod"
    assert body["statusCounts"]["berildi"] == 1
    assert body["entries"][0]["title"] == "Fizika — yillik 4"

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
            "kind": "baho",
            "applicant": "Test",
            "requestDate": "2026-08-01",
            "requestTime": "10:00",
        },
    )
    assert res.status_code == 401
