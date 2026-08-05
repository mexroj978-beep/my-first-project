"""BITIRUV API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from bitiruv.server.main import app
from bitiruv.server.store import Store, store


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
    assert res.json()["app"] == "BITIRUV"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "marosim" in meta["kinds"]
    assert "diplom" in meta["kinds"]
    assert "foto" in meta["kinds"]
    assert "kecha" in meta["kinds"]
    assert "elon" in meta["statuses"]
    assert "tayyorlanmoqda" in meta["statuses"]
    assert "surat" in meta["statuses"]
    assert meta["demoOfficeCode"] == "7ABITR"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/office/7ABITR")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7ABITR"
    assert body["office"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["photoCount"] >= 1
    assert "11-sinflar bitiruv marosimi" in [
        e["title"] for e in body["entries"]
    ]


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
            "name": "12-son bitiruv",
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
            "title": "Bitiruv marosimi · 11-A",
            "kind": "marosim",
            "applicant": "Direktor",
            "requestDate": "2026-06-25",
            "requestTime": "10:20",
            "className": "Akt zal",
            "status": "elon",
            "detail": "Attestat topshirish",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["requestTime"] == "10:20"
    assert entry.json()["entry"]["kindLabel"] == "Bitiruv marosimi"
    assert entry.json()["entry"]["applicant"] == "Direktor"
    assert entry.json()["entry"]["isReady"] is True
    assert entry.json()["entry"]["isLive"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Bitiruv marosimi · 11-A",
            "kind": "marosim",
            "applicant": "Direktor",
            "requestDate": "2026-06-25",
            "requestTime": "10:20",
            "className": "Akt zal",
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
            "requestDate": "2026-06-02",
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
            "kind": "marosim",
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
            "kind": "foto",
            "applicant": "Test",
            "requestDate": "2026-06-03",
            "requestTime": "25:99",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "surat"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "surat"
    assert toggled.json()["entry"]["isPhoto"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Aziza"
    assert office_view["offices"][0]["entriesCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["surat"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Aziza"
    assert body["statusCounts"]["surat"] == 1
    assert body["entries"][0]["title"] == "Bitiruv marosimi · 11-A"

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
            "kind": "marosim",
            "applicant": "Test",
            "requestDate": "2026-06-01",
            "requestTime": "10:00",
        },
    )
    assert res.status_code == 401
