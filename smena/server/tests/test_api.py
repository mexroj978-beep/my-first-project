"""SMENA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from smena.server.main import app
from smena.server.store import Store, store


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
    assert res.json()["app"] == "SMENA"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "birinchi" in meta["kinds"]
    assert "ikkinchi" in meta["kinds"]
    assert "qisqa" in meta["kinds"]
    assert "online" in meta["kinds"]
    assert "elon_qilindi" in meta["statuses"]
    assert "faol" in meta["statuses"]
    assert "kechiktirildi" in meta["statuses"]
    assert meta["demoOfficeCode"] == "7ASMNA"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/office/7ASMNA")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7ASMNA"
    assert body["office"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["runningCount"] >= 1
    assert "7-B · ertalabki smena" in [e["title"] for e in body["entries"]]


def test_staff_flow_create_office_and_entry() -> None:
    reg = client.post(
        "/api/staff/register",
        json={"name": "Aziza", "phone": "+998901112233"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/offices",
        headers=headers,
        json={
            "name": "12-son smena markazi",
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
            "title": "5-A · ertalab",
            "kind": "birinchi",
            "applicant": "Karimova",
            "requestDate": "2026-10-10",
            "requestTime": "07:40",
            "className": "5-A",
            "status": "elon_qilindi",
            "detail": "Tugash 12:30",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["requestTime"] == "07:40"
    assert entry.json()["entry"]["kindLabel"] == "1-smena"
    assert entry.json()["entry"]["applicant"] == "Karimova"
    assert entry.json()["entry"]["isReady"] is True
    assert entry.json()["entry"]["isLive"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "5-A · ertalab",
            "kind": "birinchi",
            "applicant": "Karimova",
            "requestDate": "2026-10-10",
            "requestTime": "07:40",
            "className": "5-A",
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
            "kind": "birinchi",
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
            "kind": "ikkinchi",
            "applicant": "Test",
            "requestDate": "2026-09-03",
            "requestTime": "25:99",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "yakunlandi"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "yakunlandi"
    assert toggled.json()["entry"]["isDone"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Aziza"
    assert office_view["offices"][0]["entriesCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["yakunlandi"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Aziza"
    assert body["statusCounts"]["yakunlandi"] == 1
    assert body["entries"][0]["title"] == "5-A · ertalab"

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
            "kind": "birinchi",
            "applicant": "Test",
            "requestDate": "2026-09-01",
            "requestTime": "10:00",
        },
    )
    assert res.status_code == 401
