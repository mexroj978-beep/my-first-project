"""OTAONA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from otaona.server.main import app
from otaona.server.store import Store, store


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
    assert res.json()["app"] == "OTAONA"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "xabar" in meta["kinds"]
    assert "murojaat" in meta["kinds"]
    assert "uchrashuv" in meta["kinds"]
    assert "tolov" in meta["kinds"]
    assert "yangi" in meta["statuses"]
    assert "jarayonda" in meta["statuses"]
    assert "javob" in meta["statuses"]
    assert meta["demoOfficeCode"] == "7AOTAO"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/office/7AOTAO")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7AOTAO"
    assert body["office"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["progressCount"] >= 1
    assert "Ota-ona yig‘ilishi · 7-A" in [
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
            "name": "12-son ota-ona",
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
            "title": "Uchrashuv · 8-B",
            "kind": "uchrashuv",
            "applicant": "Sinf rahbari",
            "requestDate": "2026-08-20",
            "requestTime": "17:20",
            "className": "8-B",
            "status": "elon",
            "detail": "Chorak yakuni",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["requestTime"] == "17:20"
    assert entry.json()["entry"]["kindLabel"] == "Uchrashuv"
    assert entry.json()["entry"]["applicant"] == "Sinf rahbari"
    assert entry.json()["entry"]["isReady"] is True
    assert entry.json()["entry"]["isLive"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Uchrashuv · 8-B",
            "kind": "uchrashuv",
            "applicant": "Sinf rahbari",
            "requestDate": "2026-08-20",
            "requestTime": "17:20",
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
            "kind": "xabar",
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
            "kind": "murojaat",
            "applicant": "Test",
            "requestDate": "2026-08-03",
            "requestTime": "25:99",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "javob"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "javob"
    assert toggled.json()["entry"]["isReply"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Aziza"
    assert office_view["offices"][0]["entriesCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["javob"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Aziza"
    assert body["statusCounts"]["javob"] == 1
    assert body["entries"][0]["title"] == "Uchrashuv · 8-B"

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
            "kind": "xabar",
            "applicant": "Test",
            "requestDate": "2026-08-01",
            "requestTime": "10:00",
        },
    )
    assert res.status_code == 401
