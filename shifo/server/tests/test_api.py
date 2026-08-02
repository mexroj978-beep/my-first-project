"""SHIFO API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from shifo.server.main import app
from shifo.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.staff = fresh.staff
    store.offices = fresh.offices
    store.visits = fresh.visits
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "SHIFO"


def test_meta_and_demo_office() -> None:
    meta = client.get("/api/meta").json()
    assert "isitma" in meta["kinds"]
    assert "jarohat" in meta["kinds"]
    assert "shoshilinch" in meta["severities"]
    assert meta["demoOfficeCode"] == "7ASHFO"
    assert meta["visitsCount"] >= 5

    pub = client.get("/api/public/office/7ASHFO")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["code"] == "7ASHFO"
    assert body["office"]["school"] == "1-son maktab"
    assert body["visitsCount"] >= 5
    assert body["openCount"] >= 1
    assert body["urgentCount"] >= 1
    assert "Aziza Karimova" in [v["studentName"] for v in body["visits"]]


def test_staff_flow_create_office_and_visit() -> None:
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
            "name": "12-son tibbiy punkt",
            "school": "12-son maktab",
            "term": "Bahor",
        },
    )
    assert created.status_code == 200
    office_id = created.json()["office"]["id"]
    office_code = created.json()["office"]["code"]
    assert created.json()["office"]["term"] == "Bahor"

    visit = client.post(
        "/api/visits",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Laylo Sobirova",
            "className": "7-A",
            "visitDate": "2026-09-01",
            "visitTime": "11:45",
            "kind": "isitma",
            "severity": "ortacha",
            "status": "qabulda",
            "detail": "Harorat 37.8",
            "treatment": "Dam olish",
        },
    )
    assert visit.status_code == 200
    visit_id = visit.json()["visit"]["id"]
    assert visit.json()["visit"]["visitDate"] == "2026-09-01"
    assert visit.json()["visit"]["visitTime"] == "11:45"
    assert visit.json()["visit"]["kindLabel"] == "Isitma"
    assert visit.json()["visit"]["severityLabel"] == "O‘rtacha"
    assert visit.json()["visit"]["isOpen"] is True
    assert visit.json()["visit"]["isUrgent"] is False

    # Duplicate student+date+time+kind rejected
    dup = client.post(
        "/api/visits",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Laylo Sobirova",
            "className": "7-A",
            "visitDate": "2026-09-01",
            "visitTime": "11:45",
            "kind": "isitma",
        },
    )
    assert dup.status_code == 400

    # Invalid kind
    bad = client.post(
        "/api/visits",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Boshqa",
            "className": "8-A",
            "visitDate": "2026-09-02",
            "visitTime": "10:00",
            "kind": "ovqat",
        },
    )
    assert bad.status_code == 400

    # Invalid severity
    bad_sev = client.post(
        "/api/visits",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Daraja xato",
            "className": "8-A",
            "visitDate": "2026-09-02",
            "visitTime": "10:30",
            "kind": "isitma",
            "severity": "ogir",
        },
    )
    assert bad_sev.status_code == 400

    # Invalid date
    bad_date = client.post(
        "/api/visits",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Sana xato",
            "className": "8-A",
            "visitDate": "32-13-2026",
            "visitTime": "10:00",
            "kind": "isitma",
        },
    )
    assert bad_date.status_code == 400

    # Invalid time
    bad_time = client.post(
        "/api/visits",
        headers=headers,
        json={
            "officeId": office_id,
            "studentName": "Vaqt xato",
            "className": "8-A",
            "visitDate": "2026-09-03",
            "visitTime": "25:99",
            "kind": "isitma",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/visits/{visit_id}/status",
        headers=headers,
        json={"status": "ota_xabardor"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["visit"]["status"] == "ota_xabardor"
    assert toggled.json()["visit"]["isOpen"] is False

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    office_view = me.json()
    assert office_view["staff"]["name"] == "Sardor"
    assert office_view["offices"][0]["visitsCount"] == 1
    assert office_view["offices"][0]["statusCounts"]["ota_xabardor"] == 1

    pub = client.get(f"/api/public/office/{office_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["office"]["staffName"] == "Sardor"
    assert body["statusCounts"]["ota_xabardor"] == 1
    assert body["visits"][0]["studentName"] == "Laylo Sobirova"

    deleted = client.delete(f"/api/visits/{visit_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/office/{office_code}")
    assert pub2.json()["visitsCount"] == 0


def test_public_office_not_found() -> None:
    res = client.get("/api/public/office/XXXXXX")
    assert res.status_code == 404


def test_visits_require_auth() -> None:
    res = client.post(
        "/api/visits",
        json={
            "officeId": "x",
            "studentName": "Test",
            "className": "7-A",
            "visitDate": "2026-09-01",
        },
    )
    assert res.status_code == 401
