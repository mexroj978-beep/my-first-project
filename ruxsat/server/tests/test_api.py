"""RUXSAT API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from ruxsat.server.main import app
from ruxsat.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.staff = fresh.staff
    store.offices = fresh.offices
    store.permits = fresh.permits
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "RUXSAT"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "erta_chiqish" in meta["reasons"]
    assert "tibbiy" in meta["reasons"]
    assert meta["demoOfficeCode"] == "7ARXST"
    assert meta["permitsCount"] >= 5

    pub = client.get("/api/public/office/7ARXST")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7ARXST"
    assert body["office"]["school"] == "1-son maktab"
    assert body["permitsCount"] >= 5
    assert body["pendingCount"] >= 1
    assert "Aziza Karimova" in [p["studentName"] for p in body["permits"]]


def test_staff_flow_create_office_and_permit() -> None:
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
            "name": "12-son ruxsatlar",
            "school": "12-son maktab",
            "term": "Bahor",
        },
    )
    assert created.status_code == 200
    office_id = created.json()["office"]["id"]
    office_code = created.json()["office"]["code"]
    assert created.json()["office"]["term"] == "Bahor"

    permit = client.post(
        "/api/permits",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Laylo Sobirova",
            "className": "7-A",
            "leaveDate": "2026-09-01",
            "leaveTime": "11:45",
            "reason": "tibbiy",
            "status": "kutilmoqda",
            "note": "Shifokor",
            "parentPhone": "+998901234567",
        },
    )
    assert permit.status_code == 200
    permit_id = permit.json()["permit"]["id"]
    assert permit.json()["permit"]["leaveDate"] == "2026-09-01"
    assert permit.json()["permit"]["leaveTime"] == "11:45"
    assert permit.json()["permit"]["reasonLabel"] == "Tibbiy"
    assert permit.json()["permit"]["isPending"] is True

    # Duplicate student+date+time rejected
    dup = client.post(
        "/api/permits",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Laylo Sobirova",
            "className": "7-A",
            "leaveDate": "2026-09-01",
            "leaveTime": "11:45",
            "reason": "oilaviy",
        },
    )
    assert dup.status_code == 400

    # Invalid reason
    bad = client.post(
        "/api/permits",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Boshqa",
            "className": "8-A",
            "leaveDate": "2026-09-02",
            "leaveTime": "10:00",
            "reason": "ovqat",
        },
    )
    assert bad.status_code == 400

    # Invalid date
    bad_date = client.post(
        "/api/permits",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Sana xato",
            "className": "8-A",
            "leaveDate": "32-13-2026",
            "leaveTime": "10:00",
            "reason": "erta_chiqish",
        },
    )
    assert bad_date.status_code == 400

    # Invalid time
    bad_time = client.post(
        "/api/permits",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Vaqt xato",
            "className": "8-A",
            "leaveDate": "2026-09-03",
            "leaveTime": "25:99",
            "reason": "erta_chiqish",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/permits/{permit_id}/status",
        headers=headers,
        json={"status": "tasdiqlangan"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["permit"]["status"] == "tasdiqlangan"
    assert toggled.json()["permit"]["isPending"] is False
    assert toggled.json()["permit"]["isApproved"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Sardor"
    assert office_view["offices"][0]["permitsCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["tasdiqlangan"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Sardor"
    assert body["statusCounts"]["tasdiqlangan"] == 1
    assert body["permits"][0]["studentName"] == "Laylo Sobirova"

    deleted = client.delete(f"/api/permits/{permit_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/office/{office_code}")
    assert pub2.json()["permitsCount"] == 0


def test_public_office_not_found() -> None:
    res = client.get("/api/public/office/XXXXXX")
    assert res.status_code == 404


def test_permits_require_auth() -> None:
    res = client.post(
        "/api/permits",
        json={
            "officeId": "x",
            "studentName": "Test",
            "className": "7-A",
            "leaveDate": "2026-09-01",
        },
    )
    assert res.status_code == 401
