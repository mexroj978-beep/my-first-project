"""MUROJAAT API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from murojaat.server.main import app
from murojaat.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.staff = fresh.staff
    store.portals = fresh.portals
    store.tickets = fresh.tickets
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "MUROJAAT"


def test_meta_and_demo_portal() -> None:
    meta = client.get("/api/meta").json()
    assert "shikoyat" in meta["kinds"]
    assert "taklif" in meta["kinds"]
    assert "ariza" in meta["kinds"]
    assert "maqtov" in meta["kinds"]
    assert "texnik" in meta["kinds"]
    assert "ovqatlanish" in meta["kinds"]
    assert "xavfsizlik" in meta["kinds"]
    assert "past" in meta["priorities"]
    assert "oddiy" in meta["priorities"]
    assert "yuqori" in meta["priorities"]
    assert "shoshilinch" in meta["priorities"]
    assert "yangi" in meta["statuses"]
    assert "korib_chiqilmoqda" in meta["statuses"]
    assert "javob_berildi" in meta["statuses"]
    assert "yechildi" in meta["statuses"]
    assert "rad_etildi" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPortalCode"] == "7AMRJT"
    assert meta["ticketsCount"] >= 5

    pub = client.get("/api/public/portal/7AMRJT")
    assert pub.status_code == 200
    body = pub.json()
    assert body["portal"]["code"] == "7AMRJT"
    assert body["portal"]["school"] == "1-son maktab"
    # Public view hides archived and contact
    assert all(t["status"] != "arxiv" for t in body["tickets"])
    assert all("contact" not in t for t in body["tickets"])
    assert body["ticketsCount"] >= 4
    assert body["urgentCount"] >= 1
    assert "Oshxonada navbat uzun" in [t["title"] for t in body["tickets"]]
    assert "M-01/26" in [t["number"] for t in body["tickets"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/portal/7AMRJT/tickets",
        json={
            "title": "Dars jadvali kechikdi",
            "kind": "shikoyat",
            "priority": "yuqori",
            "authorName": "Sardor",
            "contact": "+998901112233",
            "body": "Bugungi 3-dars 15 daqiqa kechikib boshlandi.",
        },
    )
    assert submitted.status_code == 200
    ticket = submitted.json()["ticket"]
    assert ticket["status"] == "yangi"
    assert ticket["kindLabel"] == "Shikoyat"
    assert ticket["priorityLabel"] == "Yuqori"
    assert "contact" not in ticket

    pub = client.get("/api/public/portal/7AMRJT").json()
    assert any(t["title"] == "Dars jadvali kechikdi" for t in pub["tickets"])

    reg = client.post(
        "/api/staff/register",
        json={"name": "Madina", "phone": "+998909998877"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/portals",
        headers=headers,
        json={
            "name": "12-son murojaatlar",
            "school": "12-son maktab",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    portal_id = created.json()["portal"]["id"]
    portal_code = created.json()["portal"]["code"]
    assert created.json()["portal"]["term"] == "2025–2026"

    entry = client.post(
        "/api/tickets",
        headers=headers,
        json={
            "portalId": portal_id,
            "number": "M-21/26",
            "title": "Kutubxona soati",
            "kind": "taklif",
            "priority": "oddiy",
            "status": "yangi",
            "authorName": "7-A",
            "contact": "7a@maktab.uz",
            "body": "Kutubxonani shanba kunlari ham oching.",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["ticket"]["id"]
    assert entry.json()["ticket"]["number"] == "M-21/26"
    assert entry.json()["ticket"]["kindLabel"] == "Taklif"
    assert entry.json()["ticket"]["isOpen"] is True

    dup = client.post(
        "/api/tickets",
        headers=headers,
        json={
            "portalId": portal_id,
            "number": "M-21/26",
            "title": "Boshqa",
            "kind": "ariza",
            "priority": "past",
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Takroriy raqam tekshiruvi uchun.",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/tickets",
        headers=headers,
        json={
            "portalId": portal_id,
            "number": "M-22/26",
            "title": "Test",
            "kind": "astronomiya",
            "priority": "oddiy",
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Noto‘g‘ri tur tekshiruvi.",
        },
    )
    assert bad.status_code == 400

    bad_priority = client.post(
        "/api/tickets",
        headers=headers,
        json={
            "portalId": portal_id,
            "number": "M-23/26",
            "title": "Test",
            "kind": "shikoyat",
            "priority": "ultra",
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Noto‘g‘ri ustuvorlik.",
        },
    )
    assert bad_priority.status_code == 400

    toggled = client.patch(
        f"/api/tickets/{entry_id}/status",
        headers=headers,
        json={"status": "javob_berildi", "reply": "Shanba 10:00–13:00 ochiq."},
    )
    assert toggled.status_code == 200
    assert toggled.json()["ticket"]["status"] == "javob_berildi"
    assert toggled.json()["ticket"]["hasReply"] is True
    assert toggled.json()["ticket"]["isReplied"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Madina"
    assert board_view["portals"][0]["ticketsCount"] == 1
    assert board_view["portals"][0]["statusCounts"]["javob_berildi"] == 1
    assert board_view["portals"][0]["tickets"][0]["contact"] == "7a@maktab.uz"

    pub2 = client.get(f"/api/public/portal/{portal_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["portal"]["staffName"] == "Madina"
    assert body["statusCounts"]["javob_berildi"] == 1
    assert body["tickets"][0]["title"] == "Kutubxona soati"
    assert "contact" not in body["tickets"][0]

    deleted = client.delete(f"/api/tickets/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/portal/{portal_code}")
    assert pub3.json()["ticketsCount"] == 0


def test_public_portal_not_found() -> None:
    res = client.get("/api/public/portal/XXXXXX")
    assert res.status_code == 404


def test_tickets_require_auth() -> None:
    res = client.post(
        "/api/tickets",
        json={
            "portalId": "x",
            "title": "Test",
            "kind": "shikoyat",
            "priority": "oddiy",
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
