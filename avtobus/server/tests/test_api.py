"""AVTOBUS API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from avtobus.server.main import app
from avtobus.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.dispatchers = fresh.dispatchers
    store.routes = fresh.routes
    store.stops = fresh.stops
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "AVTOBUS"


def test_meta_and_demo_route() -> None:
    meta = client.get("/api/meta").json()
    assert "ertalab" in meta["shifts"]
    assert "borish" in meta["directions"]
    assert meta["demoRouteCode"] == "7AAVTO"

    pub = client.get("/api/public/route/7AAVTO")
    assert pub.status_code == 200
    body = pub.json()
    assert body["route"]["name"] == "1-son marshrut"
    assert body["stopsCount"] >= 1
    assert body["activeCount"] >= 1
    assert any(s["isActive"] for s in body["stops"])


def test_dispatcher_flow_route_and_stops() -> None:
    reg = client.post(
        "/api/dispatchers/register",
        json={"name": "Sardor", "phone": "+998901234567"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/routes",
        headers=headers,
        json={
            "name": "5-son marshrut",
            "school": "5-son maktab",
            "busNumber": "12",
            "shift": "kechki",
        },
    )
    assert created.status_code == 200
    route_id = created.json()["route"]["id"]
    route_code = created.json()["route"]["code"]
    assert created.json()["route"]["shiftLabel"] == "Kechki"

    stop = client.post(
        "/api/stops",
        headers=headers,
        json={
            "routeId": route_id,
            "title": "Yunusobod-4",
            "arriveTime": "07:20",
            "direction": "borish",
            "status": "faol",
            "order": 1,
            "note": "Metro yonida",
        },
    )
    assert stop.status_code == 200
    stop_id = stop.json()["stop"]["id"]
    assert stop.json()["stop"]["arriveTime"] == "07:20"
    assert stop.json()["stop"]["directionLabel"].startswith("Borish")
    assert stop.json()["stop"]["isActive"] is True

    # Duplicate title+time+direction rejected
    dup = client.post(
        "/api/stops",
        headers=headers,
        json={
            "routeId": route_id,
            "title": "Yunusobod-4",
            "arriveTime": "07:20",
            "direction": "borish",
        },
    )
    assert dup.status_code == 400

    # Invalid direction
    bad = client.post(
        "/api/stops",
        headers=headers,
        json={
            "routeId": route_id,
            "title": "Boshqa bekat",
            "arriveTime": "07:30",
            "direction": "chapga",
        },
    )
    assert bad.status_code == 400

    # Invalid time
    bad_time = client.post(
        "/api/stops",
        headers=headers,
        json={
            "routeId": route_id,
            "title": "Vaqt xato",
            "arriveTime": "25:90",
            "direction": "borish",
        },
    )
    assert bad_time.status_code == 400

    toggled = client.patch(
        f"/api/stops/{stop_id}/status",
        headers=headers,
        json={"status": "toxtatilgan"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["stop"]["status"] == "toxtatilgan"
    assert toggled.json()["stop"]["isActive"] is False

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    desk = me.json()
    assert desk["dispatcher"]["name"] == "Sardor"
    assert desk["routes"][0]["stopsCount"] == 1
    assert desk["routes"][0]["statusCounts"]["toxtatilgan"] == 1

    pub = client.get(f"/api/public/route/{route_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["route"]["dispatcherName"] == "Sardor"
    assert body["statusCounts"]["toxtatilgan"] == 1
    assert body["stops"][0]["title"] == "Yunusobod-4"

    deleted = client.delete(f"/api/stops/{stop_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/route/{route_code}")
    assert pub2.json()["stopsCount"] == 0


def test_public_route_not_found() -> None:
    res = client.get("/api/public/route/XXXXXX")
    assert res.status_code == 404


def test_stops_require_auth() -> None:
    res = client.post(
        "/api/stops",
        json={
            "routeId": "x",
            "title": "Test",
            "arriveTime": "08:00",
            "direction": "borish",
        },
    )
    assert res.status_code == 401
