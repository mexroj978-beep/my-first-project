from fastapi.testclient import TestClient

from yangi.server.main import app
from yangi.server.store import Store, store


def setup_function() -> None:
    """Har bir testdan oldin toza ombor."""
    fresh = Store()
    store.donors = fresh.donors
    store.users = fresh.users
    store.sessions = fresh.sessions
    store.otps = fresh.otps
    store.requests = fresh.requests


client = TestClient(app)


def test_health():
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "YAGI"


def test_otp_flow_and_match():
    otp = client.post("/api/auth/otp", json={"phone": "901234567"}).json()
    assert otp["ok"]
    assert len(otp["demoCode"]) == 6

    verified = client.post(
        "/api/auth/verify",
        json={"phone": "901234567", "code": otp["demoCode"]},
    ).json()
    token = verified["token"]
    headers = {"Authorization": f"Bearer {token}"}

    profile = client.post(
        "/api/me/profile",
        headers=headers,
        json={
            "name": "Test Bemor",
            "role": "patient",
            "bloodType": "A+",
            "city": "Toshkent",
            "lat": 41.2995,
            "lng": 69.2401,
        },
    )
    assert profile.status_code == 200

    created = client.post(
        "/api/requests",
        headers=headers,
        json={
            "bloodType": "O-",
            "units": 1,
            "hospitalName": "Test klinika",
            "city": "Toshkent",
            "lat": 41.3,
            "lng": 69.25,
            "urgency": "urgent",
            "boosted": True,
            "radiusKm": 15,
            "note": "test",
        },
    )
    assert created.status_code == 200
    body = created.json()
    assert body["matches"]
    assert body["request"]["status"] == "matched"


def test_index_html():
    res = client.get("/")
    assert res.status_code == 200
    assert "YAGI" in res.text
