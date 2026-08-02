"""QONGIROQ API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from qongiroq.server.main import app
from qongiroq.server.store import Store, store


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
    assert res.json()["app"] == "QONGIROQ"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "dars_boshlandi" in meta["kinds"]
    assert "tanaffus" in meta["kinds"]
    assert "juma" in meta["weekdays"]
    assert meta["demoOfficeCode"] == "7AQNGR"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/office/7AQNGR")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7AQNGR"
    assert body["office"]["school"] == "1-son maktab"
    assert body["entriesCount"] >= 5
    assert body["activeCount"] >= 1
    assert "1-dars boshlanishi" in [e["title"] for e in body["entries"]]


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
            "name": "12-son qo‘ng‘iroq idorasi",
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
            "title": "2-dars boshlanishi",
            "kind": "dars_boshlandi",
            "weekday": "har_kun",
            "bellTime": "08:55",
            "periodNo": "2",
            "status": "faol",
            "detail": "Asosiy smena",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["entry"]["id"]
    assert entry.json()["entry"]["bellTime"] == "08:55"
    assert entry.json()["entry"]["kindLabel"] == "Dars boshlanishi"
    assert entry.json()["entry"]["weekdayLabel"] == "Har kun"
    assert entry.json()["entry"]["isActive"] is True
    assert entry.json()["entry"]["isDaily"] is True

    # Duplicate title+kind+weekday+time rejected
    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "2-dars boshlanishi",
            "kind": "dars_boshlandi",
            "weekday": "har_kun",
            "bellTime": "08:55",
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
            "kind": "signal",
            "weekday": "har_kun",
            "bellTime": "09:00",
        },
    )
    assert bad.status_code == 400

    # Invalid weekday
    bad_day = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Yakshanba",
            "kind": "maxsus",
            "weekday": "yakshanba",
            "bellTime": "10:00",
        },
    )
    assert bad_day.status_code == 400

    # Invalid time
    bad_time = client.post(
        "/api/entries",
        headers=headers,
        json={
            "officeId": office_id,
            "title": "Vaqt xato",
            "kind": "tanaffus",
            "weekday": "dushanba",
            "bellTime": "25:99",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={"status": "vaqtincha"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "vaqtincha"
    assert toggled.json()["entry"]["isTemp"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Sardor"
    assert office_view["offices"][0]["entriesCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["vaqtincha"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Sardor"
    assert body["statusCounts"]["vaqtincha"] == 1
    assert body["entries"][0]["title"] == "2-dars boshlanishi"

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
            "kind": "tanaffus",
            "weekday": "har_kun",
            "bellTime": "10:00",
        },
    )
    assert res.status_code == 401
