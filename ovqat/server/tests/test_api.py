"""OVQAT API tests."""

from __future__ import annotations

from datetime import date, timedelta

from fastapi.testclient import TestClient

from ovqat.server.main import app
from ovqat.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.managers = fresh.managers
    store.canteens = fresh.canteens
    store.menus = fresh.menus
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "OVQAT"


def test_meta_and_demo_canteen() -> None:
    meta = client.get("/api/meta").json()
    assert "tushlik" in meta["mealTypes"]
    assert meta["demoCanteenCode"] == "7AOVQT"

    pub = client.get("/api/public/canteen/7AOVQT")
    assert pub.status_code == 200
    body = pub.json()
    assert body["canteen"]["name"] == "1-son maktab oshxonasi"
    assert body["menusCount"] >= 1
    assert body["todayCount"] >= 1
    assert any(m["isToday"] for m in body["menus"])
    assert body["days"]


def test_manager_flow_canteen_and_menus() -> None:
    reg = client.post(
        "/api/managers/register",
        json={"name": "Aziza", "phone": "+998901234567"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/canteens",
        headers=headers,
        json={"name": "5-son oshxona", "school": "5-son maktab"},
    )
    assert created.status_code == 200
    canteen_id = created.json()["canteen"]["id"]
    canteen_code = created.json()["canteen"]["code"]

    day = (date.today() + timedelta(days=3)).isoformat()
    menu = client.post(
        "/api/menus",
        headers=headers,
        json={
            "canteenId": canteen_id,
            "day": day,
            "mealType": "tushlik",
            "title": "Maxsus tushlik",
            "dishes": "Lag‘mon, salat, choy",
            "note": "12:40",
            "vegetarian": False,
        },
    )
    assert menu.status_code == 200
    menu_id = menu.json()["menu"]["id"]
    assert menu.json()["menu"]["mealLabel"] == "Tushlik"
    assert menu.json()["menu"]["day"] == day

    # Duplicate day+meal rejected
    dup = client.post(
        "/api/menus",
        headers=headers,
        json={
            "canteenId": canteen_id,
            "day": day,
            "mealType": "tushlik",
            "title": "Takror",
            "dishes": "Boshqa taom",
        },
    )
    assert dup.status_code == 400

    # Invalid meal type
    bad = client.post(
        "/api/menus",
        headers=headers,
        json={
            "canteenId": canteen_id,
            "day": day,
            "mealType": "kechki",
            "title": "Xato",
            "dishes": "Noto‘g‘ri tur",
        },
    )
    assert bad.status_code == 400

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    desk = me.json()
    assert desk["manager"]["name"] == "Aziza"
    assert desk["canteens"][0]["menusCount"] == 1

    pub = client.get(f"/api/public/canteen/{canteen_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["canteen"]["managerName"] == "Aziza"
    assert body["mealCounts"]["tushlik"] == 1
    assert body["menus"][0]["title"] == "Maxsus tushlik"

    deleted = client.delete(f"/api/menus/{menu_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/canteen/{canteen_code}")
    assert pub2.json()["menusCount"] == 0


def test_public_canteen_not_found() -> None:
    res = client.get("/api/public/canteen/XXXXXX")
    assert res.status_code == 404


def test_menus_require_auth() -> None:
    res = client.post(
        "/api/menus",
        json={
            "canteenId": "x",
            "day": date.today().isoformat(),
            "mealType": "tushlik",
            "title": "Test",
            "dishes": "Taom",
        },
    )
    assert res.status_code == 401
