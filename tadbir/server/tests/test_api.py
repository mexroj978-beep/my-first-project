"""TADBIR API tests."""

from __future__ import annotations

from datetime import date, timedelta

from fastapi.testclient import TestClient

from tadbir.server.main import app
from tadbir.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.organizers = fresh.organizers
    store.calendars = fresh.calendars
    store.events = fresh.events
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "TADBIR"


def test_meta_and_demo_calendar() -> None:
    meta = client.get("/api/meta").json()
    assert "bayram" in meta["types"]
    assert meta["demoCalendarCode"] == "7ATDBR"

    pub = client.get("/api/public/calendar/7ATDBR")
    assert pub.status_code == 200
    body = pub.json()
    assert body["calendar"]["name"] == "1-son maktab tadbirlari"
    assert body["eventsCount"] >= 1
    assert body["upcomingCount"] >= 1
    assert any(e["isUpcoming"] for e in body["events"])


def test_organizer_flow_calendar_and_events() -> None:
    reg = client.post(
        "/api/organizers/register",
        json={"name": "Sardor", "phone": "+998901234567"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/calendars",
        headers=headers,
        json={"name": "5-son tadbirlar", "school": "5-son maktab"},
    )
    assert created.status_code == 200
    calendar_id = created.json()["calendar"]["id"]
    calendar_code = created.json()["calendar"]["code"]

    event_date = (date.today() + timedelta(days=3)).isoformat()
    event = client.post(
        "/api/events",
        headers=headers,
        json={
            "calendarId": calendar_id,
            "title": "Kitob festivali",
            "eventDate": event_date,
            "eventType": "konsert",
            "status": "rejalashtirilgan",
            "place": "Kutubxona",
            "audience": "5–7 sinflar",
            "note": "She’r o‘qish",
        },
    )
    assert event.status_code == 200
    event_id = event.json()["event"]["id"]
    assert event.json()["event"]["typeLabel"] == "Konsert"
    assert event.json()["event"]["isUpcoming"] is True

    # Duplicate title+date rejected
    dup = client.post(
        "/api/events",
        headers=headers,
        json={
            "calendarId": calendar_id,
            "title": "Kitob festivali",
            "eventDate": event_date,
            "eventType": "bayram",
        },
    )
    assert dup.status_code == 400

    # Invalid type
    bad = client.post(
        "/api/events",
        headers=headers,
        json={
            "calendarId": calendar_id,
            "title": "Boshqa tadbir",
            "eventDate": event_date,
            "eventType": "party",
        },
    )
    assert bad.status_code == 400

    toggled = client.patch(
        f"/api/events/{event_id}/status",
        headers=headers,
        json={"status": "yakunlangan"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["event"]["status"] == "yakunlangan"
    assert toggled.json()["event"]["isUpcoming"] is False

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    desk = me.json()
    assert desk["organizer"]["name"] == "Sardor"
    assert desk["calendars"][0]["eventsCount"] == 1
    assert desk["calendars"][0]["statusCounts"]["yakunlangan"] == 1

    pub = client.get(f"/api/public/calendar/{calendar_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["calendar"]["organizerName"] == "Sardor"
    assert body["statusCounts"]["yakunlangan"] == 1
    assert body["events"][0]["title"] == "Kitob festivali"

    deleted = client.delete(f"/api/events/{event_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/calendar/{calendar_code}")
    assert pub2.json()["eventsCount"] == 0


def test_public_calendar_not_found() -> None:
    res = client.get("/api/public/calendar/XXXXXX")
    assert res.status_code == 404


def test_events_require_auth() -> None:
    res = client.post(
        "/api/events",
        json={
            "calendarId": "x",
            "title": "Test",
            "eventDate": "2026-09-01",
            "eventType": "bayram",
        },
    )
    assert res.status_code == 401
