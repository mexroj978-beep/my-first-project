"""NAVBAT API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from navbat.server.main import app
from navbat.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.staff = fresh.staff
    store.offices = fresh.offices
    store.duties = fresh.duties
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "NAVBAT"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "kirish" in meta["kinds"]
    assert "oshxona" in meta["kinds"]
    assert "ertalab" in meta["shifts"]
    assert meta["demoOfficeCode"] == "7ANAVB"
    assert meta["dutiesCount"] >= 5

    pub = client.get("/api/public/office/7ANAVB")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7ANAVB"
    assert body["office"]["school"] == "1-son maktab"
    assert body["dutiesCount"] >= 5
    assert body["openCount"] >= 1
    assert body["activeCount"] >= 1
    assert "Aziza Karimova" in [d["studentName"] for d in body["duties"]]


def test_staff_flow_create_office_and_duty() -> None:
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
            "name": "12-son navbatchilik",
            "school": "12-son maktab",
            "term": "Bahor",
        },
    )
    assert created.status_code == 200
    office_id = created.json()["office"]["id"]
    office_code = created.json()["office"]["code"]
    assert created.json()["office"]["term"] == "Bahor"

    duty = client.post(
        "/api/duties",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Laylo Sobirova",
            "className": "7-A",
            "dutyDate": "2026-09-01",
            "dutyTime": "08:15",
            "kind": "kirish",
            "shift": "ertalab",
            "status": "rejalashtirilgan",
            "detail": "Asosiy eshik",
            "partner": "Aziza",
        },
    )
    assert duty.status_code == 200
    duty_id = duty.json()["duty"]["id"]
    assert duty.json()["duty"]["dutyDate"] == "2026-09-01"
    assert duty.json()["duty"]["dutyTime"] == "08:15"
    assert duty.json()["duty"]["kindLabel"] == "Kirish"
    assert duty.json()["duty"]["shiftLabel"] == "Ertalab"
    assert duty.json()["duty"]["isOpen"] is True
    assert duty.json()["duty"]["isActive"] is False

    # Duplicate student+date+time+kind rejected
    dup = client.post(
        "/api/duties",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Laylo Sobirova",
            "className": "7-A",
            "dutyDate": "2026-09-01",
            "dutyTime": "08:15",
            "kind": "kirish",
        },
    )
    assert dup.status_code == 400

    # Invalid kind
    bad = client.post(
        "/api/duties",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Boshqa",
            "className": "8-A",
            "dutyDate": "2026-09-02",
            "dutyTime": "10:00",
            "kind": "sportzal",
        },
    )
    assert bad.status_code == 400

    # Invalid shift
    bad_shift = client.post(
        "/api/duties",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Smena xato",
            "className": "8-A",
            "dutyDate": "2026-09-02",
            "dutyTime": "10:30",
            "kind": "kirish",
            "shift": "tungi",
        },
    )
    assert bad_shift.status_code == 400

    # Invalid date
    bad_date = client.post(
        "/api/duties",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Sana xato",
            "className": "8-A",
            "dutyDate": "32-13-2026",
            "dutyTime": "10:00",
            "kind": "kirish",
        },
    )
    assert bad_date.status_code == 400

    # Invalid time
    bad_time = client.post(
        "/api/duties",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Vaqt xato",
            "className": "8-A",
            "dutyDate": "2026-09-03",
            "dutyTime": "25:99",
            "kind": "kirish",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/duties/{duty_id}/status",
        headers=headers,
        json={"status": "faol"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["duty"]["status"] == "faol"
    assert toggled.json()["duty"]["isActive"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Sardor"
    assert office_view["offices"][0]["dutiesCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["faol"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Sardor"
    assert body["statusCounts"]["faol"] == 1
    assert body["duties"][0]["studentName"] == "Laylo Sobirova"

    deleted = client.delete(f"/api/duties/{duty_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/office/{office_code}")
    assert pub2.json()["dutiesCount"] == 0


def test_public_office_not_found() -> None:
    res = client.get("/api/public/office/XXXXXX")
    assert res.status_code == 404


def test_duties_require_auth() -> None:
    res = client.post(
        "/api/duties",
        json={
            "officeId": "x",
            "studentName": "Test",
            "className": "7-A",
            "dutyDate": "2026-09-01",
        },
    )
    assert res.status_code == 401
