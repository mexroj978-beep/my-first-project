"""XULQ API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from xulq.server.main import app
from xulq.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.staff = fresh.staff
    store.offices = fresh.offices
    store.notes = fresh.notes
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "XULQ"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "maqtov" in meta["kinds"]
    assert "ogohlantirish" in meta["kinds"]
    assert meta["demoOfficeCode"] == "7AXULQ"
    assert meta["notesCount"] >= 5

    pub = client.get("/api/public/office/7AXULQ")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7AXULQ"
    assert body["office"]["school"] == "1-son maktab"
    assert body["notesCount"] >= 5
    assert body["newCount"] >= 1
    assert body["positiveCount"] >= 1
    assert "Aziza Karimova" in [n["studentName"] for n in body["notes"]]


def test_staff_flow_create_office_and_note() -> None:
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
            "name": "12-son xulq",
            "school": "12-son maktab",
            "term": "Bahor",
        },
    )
    assert created.status_code == 200
    office_id = created.json()["office"]["id"]
    office_code = created.json()["office"]["code"]
    assert created.json()["office"]["term"] == "Bahor"

    note = client.post(
        "/api/notes",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Laylo Sobirova",
            "className": "7-A",
            "noteDate": "2026-09-01",
            "noteTime": "11:45",
            "kind": "maqtov",
            "status": "yangi",
            "detail": "Yaxshi javob berdi",
            "subject": "Kimyo",
        },
    )
    assert note.status_code == 200
    note_id = note.json()["note"]["id"]
    assert note.json()["note"]["noteDate"] == "2026-09-01"
    assert note.json()["note"]["noteTime"] == "11:45"
    assert note.json()["note"]["kindLabel"] == "Maqtov"
    assert note.json()["note"]["isPositive"] is True
    assert note.json()["note"]["isNew"] is True

    # Duplicate student+date+time+kind rejected
    dup = client.post(
        "/api/notes",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Laylo Sobirova",
            "className": "7-A",
            "noteDate": "2026-09-01",
            "noteTime": "11:45",
            "kind": "maqtov",
        },
    )
    assert dup.status_code == 400

    # Invalid kind
    bad = client.post(
        "/api/notes",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Boshqa",
            "className": "8-A",
            "noteDate": "2026-09-02",
            "noteTime": "10:00",
            "kind": "ovqat",
        },
    )
    assert bad.status_code == 400

    # Invalid date
    bad_date = client.post(
        "/api/notes",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Sana xato",
            "className": "8-A",
            "noteDate": "32-13-2026",
            "noteTime": "10:00",
            "kind": "maqtov",
        },
    )
    assert bad_date.status_code == 400

    # Invalid time
    bad_time = client.post(
        "/api/notes",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Vaqt xato",
            "className": "8-A",
            "noteDate": "2026-09-03",
            "noteTime": "25:99",
            "kind": "maqtov",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/notes/{note_id}/status",
        headers=headers,
        json={"status": "ota_xabardor"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["note"]["status"] == "ota_xabardor"
    assert toggled.json()["note"]["isNew"] is False

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Sardor"
    assert office_view["offices"][0]["notesCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["ota_xabardor"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Sardor"
    assert body["statusCounts"]["ota_xabardor"] == 1
    assert body["notes"][0]["studentName"] == "Laylo Sobirova"

    deleted = client.delete(f"/api/notes/{note_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/office/{office_code}")
    assert pub2.json()["notesCount"] == 0


def test_public_office_not_found() -> None:
    res = client.get("/api/public/office/XXXXXX")
    assert res.status_code == 404


def test_notes_require_auth() -> None:
    res = client.post(
        "/api/notes",
        json={
            "officeId": "x",
            "studentName": "Test",
            "className": "7-A",
            "noteDate": "2026-09-01",
        },
    )
    assert res.status_code == 401
