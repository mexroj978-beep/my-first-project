"""KLUB API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from klub.server.main import app
from klub.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.coordinators = fresh.coordinators
    store.catalogs = fresh.catalogs
    store.clubs = fresh.clubs
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "KLUB"


def test_meta_and_demo_catalog() -> None:
    meta = client.get("/api/meta").json()
    assert "sport" in meta["categories"]
    assert "dushanba" in meta["days"]
    assert meta["demoCatalogCode"] == "7AKLUB"

    pub = client.get("/api/public/catalog/7AKLUB")
    assert pub.status_code == 200
    body = pub.json()
    assert body["catalog"]["school"] == "1-son maktab"
    assert body["clubsCount"] >= 1
    assert body["openCount"] >= 1
    assert any(c["isOpen"] for c in body["clubs"])


def test_coordinator_flow_catalog_and_clubs() -> None:
    reg = client.post(
        "/api/coordinators/register",
        json={"name": "Sardor", "phone": "+998901234567"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/catalogs",
        headers=headers,
        json={
            "name": "5-son maktab to‘garaklari",
            "school": "5-son maktab",
            "season": "Bahor",
        },
    )
    assert created.status_code == 200
    catalog_id = created.json()["catalog"]["id"]
    catalog_code = created.json()["catalog"]["code"]
    assert created.json()["catalog"]["season"] == "Bahor"

    club = client.post(
        "/api/clubs",
        headers=headers,
        json={
            "catalogId": catalog_id,
            "title": "Shaxmat",
            "category": "sport",
            "day": "juma",
            "meetTime": "15:30",
            "room": "Kabinet 3",
            "teacher": "O. Nazarov",
            "capacity": 12,
            "status": "ochiq",
            "note": "Doska bor",
        },
    )
    assert club.status_code == 200
    club_id = club.json()["club"]["id"]
    assert club.json()["club"]["meetTime"] == "15:30"
    assert club.json()["club"]["dayLabel"] == "Juma"
    assert club.json()["club"]["isOpen"] is True

    # Duplicate title+day+time rejected
    dup = client.post(
        "/api/clubs",
        headers=headers,
        json={
            "catalogId": catalog_id,
            "title": "Shaxmat",
            "category": "sport",
            "day": "juma",
            "meetTime": "15:30",
        },
    )
    assert dup.status_code == 400

    # Invalid category
    bad = client.post(
        "/api/clubs",
        headers=headers,
        json={
            "catalogId": catalog_id,
            "title": "Boshqa",
            "category": "ovqat",
            "day": "juma",
            "meetTime": "16:00",
        },
    )
    assert bad.status_code == 400

    # Invalid time
    bad_time = client.post(
        "/api/clubs",
        headers=headers,
        json={
            "catalogId": catalog_id,
            "title": "Vaqt xato",
            "category": "fan",
            "day": "dushanba",
            "meetTime": "25:90",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/clubs/{club_id}/status",
        headers=headers,
        json={"status": "yopiq"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["club"]["status"] == "yopiq"
    assert toggled.json()["club"]["isOpen"] is False

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    desk = me.json()
    assert desk["coordinator"]["name"] == "Sardor"
    assert desk["catalogs"][0]["clubsCount"] == 1
    assert desk["catalogs"][0]["statusCounts"]["yopiq"] == 1

    pub = client.get(f"/api/public/catalog/{catalog_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["catalog"]["coordinatorName"] == "Sardor"
    assert body["statusCounts"]["yopiq"] == 1
    assert body["clubs"][0]["title"] == "Shaxmat"

    deleted = client.delete(f"/api/clubs/{club_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/catalog/{catalog_code}")
    assert pub2.json()["clubsCount"] == 0


def test_public_catalog_not_found() -> None:
    res = client.get("/api/public/catalog/XXXXXX")
    assert res.status_code == 404


def test_clubs_require_auth() -> None:
    res = client.post(
        "/api/clubs",
        json={
            "catalogId": "x",
            "title": "Test",
            "category": "sport",
            "day": "dushanba",
            "meetTime": "15:00",
        },
    )
    assert res.status_code == 401
