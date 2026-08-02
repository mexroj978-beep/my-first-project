"""TOPILMA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from topilma.server.main import app
from topilma.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.staff = fresh.staff
    store.desks = fresh.desks
    store.items = fresh.items
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "TOPILMA"


def test_meta_and_demo_desk() -> None:
    meta = client.get("/api/meta").json()
    assert "kiyim" in meta["kinds"]
    assert "saqlanmoqda" in meta["statuses"]
    assert meta["demoDeskCode"] == "7ATOPL"

    pub = client.get("/api/public/desk/7ATOPL")
    assert pub.status_code == 200
    body = pub.json()
    assert body["desk"]["school"] == "1-son maktab"
    assert body["itemsCount"] >= 1
    assert body["storedCount"] >= 1
    assert any(i["isStored"] for i in body["items"])


def test_staff_flow_desk_and_items() -> None:
    reg = client.post(
        "/api/staff/register",
        json={"name": "Sardor", "phone": "+998901234567"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/desks",
        headers=headers,
        json={
            "name": "5-son topilmalar",
            "school": "5-son maktab",
            "term": "Bahor",
        },
    )
    assert created.status_code == 200
    desk_id = created.json()["desk"]["id"]
    desk_code = created.json()["desk"]["code"]
    assert created.json()["desk"]["term"] == "Bahor"

    item = client.post(
        "/api/items",
        headers=headers,
        json={
            "deskId": desk_id,
            "title": "Qizil sharf",
            "kind": "kiyim",
            "foundDate": "2026-09-01",
            "place": "Akt zal",
            "color": "qizil",
            "status": "saqlanmoqda",
            "note": "Yangi ko‘rinadi",
            "contact": "Navbatchi",
        },
    )
    assert item.status_code == 200
    item_id = item.json()["item"]["id"]
    assert item.json()["item"]["foundDate"] == "2026-09-01"
    assert item.json()["item"]["kindLabel"] == "Kiyim"
    assert item.json()["item"]["isStored"] is True

    # Duplicate title+date+place rejected
    dup = client.post(
        "/api/items",
        headers=headers,
        json={
            "deskId": desk_id,
            "title": "Qizil sharf",
            "kind": "kiyim",
            "foundDate": "2026-09-01",
            "place": "Akt zal",
        },
    )
    assert dup.status_code == 400

    # Invalid kind
    bad = client.post(
        "/api/items",
        headers=headers,
        json={
            "deskId": desk_id,
            "title": "Boshqa",
            "kind": "ovqat",
            "foundDate": "2026-09-02",
            "place": "Oshxona",
        },
    )
    assert bad.status_code == 400

    # Invalid date
    bad_date = client.post(
        "/api/items",
        headers=headers,
        json={
            "deskId": desk_id,
            "title": "Sana xato",
            "kind": "sumka",
            "foundDate": "32-13-2026",
            "place": "Koridor",
        },
    )
    assert bad_date.status_code == 400

    toggled = client.patch(
        f"/api/items/{item_id}/status",
        headers=headers,
        json={"status": "egasiga_berildi"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["item"]["status"] == "egasiga_berildi"
    assert toggled.json()["item"]["isStored"] is False

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    desk_view = me.json()
    assert desk_view["staff"]["name"] == "Sardor"
    assert desk_view["desks"][0]["itemsCount"] == 1
    assert desk_view["desks"][0]["statusCounts"]["egasiga_berildi"] == 1

    pub = client.get(f"/api/public/desk/{desk_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["desk"]["staffName"] == "Sardor"
    assert body["statusCounts"]["egasiga_berildi"] == 1
    assert body["items"][0]["title"] == "Qizil sharf"

    deleted = client.delete(f"/api/items/{item_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/desk/{desk_code}")
    assert pub2.json()["itemsCount"] == 0


def test_public_desk_not_found() -> None:
    res = client.get("/api/public/desk/XXXXXX")
    assert res.status_code == 404


def test_items_require_auth() -> None:
    res = client.post(
        "/api/items",
        json={
            "deskId": "x",
            "title": "Test",
            "kind": "kiyim",
            "foundDate": "2026-09-01",
        },
    )
    assert res.status_code == 401
