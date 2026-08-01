"""API oqimi: turniket webhook, admin panel, to'lov sahifasi."""
import asyncio

import httpx

from app.database import SessionLocal, init_db
from app.main import app
from app.models.parent import Parent
from app.services.payment import PaymentService
from app.services.subscription import SubscriptionService
from app.utils.timeutil import utcnow

ADMIN = {"X-Admin-Key": "test-admin-key"}
HOOK = {"X-Webhook-Secret": "test-webhook-secret"}


def client() -> httpx.AsyncClient:
    return httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test")


async def _setup(card: str, code: str) -> int:
    """Maktab + o'quvchi + qurilma + botda ro'yxatdan o'tgan ota-ona."""
    await init_db()
    async with client() as c:
        school = (await c.post("/api/schools", headers=ADMIN, json={"name": "15-maktab"})).json()
        student = (await c.post("/api/students", headers=ADMIN, json={
            "school_id": school["id"], "first_name": "Ali", "last_name": "Karimov",
            "class_name": "5-A", "card_id": card,
        })).json()
        await c.post("/api/devices", headers=ADMIN, json={
            "school_id": school["id"], "device_code": code, "name": "Kirish",
            "location": "1-qavat", "direction": "in",
        })
        parent = (await c.post("/api/parents", headers=ADMIN, json={
            "full_name": "Karim Karimov", "phone": "+998901234567", "student_ids": [student["id"]],
        })).json()
    async with SessionLocal() as db:
        p = await db.get(Parent, parent["id"])
        p.telegram_chat_id = 900000 + p.id
        p.bot_registered_at = utcnow()
        await db.commit()
    return parent["id"]


def test_health_and_admin_page():
    async def run():
        await init_db()
        async with client() as c:
            assert (await c.get("/health")).json()["ok"] is True
            assert (await c.get("/admin")).status_code == 200

    asyncio.run(run())


def test_admin_requires_key():
    async def run():
        await init_db()
        async with client() as c:
            assert (await c.get("/api/parents")).status_code == 422
            assert (await c.get("/api/parents", headers={"X-Admin-Key": "xato"})).status_code == 401

    asyncio.run(run())


def test_turnstile_rejects_wrong_secret():
    async def run():
        await init_db()
        async with client() as c:
            r = await c.post("/webhooks/turnstile", headers={"X-Webhook-Secret": "xato"},
                             json={"card_id": "x", "device_code": "y", "direction": "in"})
            assert r.status_code == 401

    asyncio.run(run())


def test_turnstile_event_and_parent_list():
    async def run():
        pid = await _setup("A001", "GATE_A")
        async with client() as c:
            r = await c.post("/webhooks/turnstile", headers=HOOK,
                             json={"card_id": "A001", "device_code": "GATE_A", "direction": "in"})
            assert r.status_code == 200, r.text
            assert r.json()["success"] is True
            assert r.json()["student_name"] == "Ali Karimov"

            parents = (await c.get("/api/parents", headers=ADMIN)).json()
            me = next(p for p in parents if p["id"] == pid)
            assert "sinov" in me["subscription_status"].lower()

            att = (await c.get("/api/attendance", headers=ADMIN)).json()
            assert att[0]["card_id"] == "A001"

    asyncio.run(run())


def test_turnstile_unknown_card():
    async def run():
        await _setup("A002", "GATE_B")
        async with client() as c:
            r = await c.post("/webhooks/turnstile", headers=HOOK,
                             json={"card_id": "YO-Q", "device_code": "GATE_B", "direction": "in"})
            assert r.status_code == 200
            assert r.json()["success"] is False

    asyncio.run(run())


def test_payment_page_needs_secret_token():
    async def run():
        pid = await _setup("A003", "GATE_C")
        async with SessionLocal() as db:
            p = await db.get(Parent, pid)
            cfg = await SubscriptionService.get_settings(db)
            order = await PaymentService().create_order(db, p, cfg)
            token, oid = order.access_token, order.id

        async with client() as c:
            assert (await c.get(f"/pay/{token}")).status_code == 200
            # Raqamli ID bilan begona buyurtmaga kirish mumkin bo'lmasligi kerak
            assert (await c.get(f"/pay/{oid}")).status_code == 404
            assert (await c.post(f"/pay/{oid}/done")).status_code == 404

    asyncio.run(run())


def test_payment_completes_subscription():
    async def run():
        pid = await _setup("A004", "GATE_D")
        async with SessionLocal() as db:
            p = await db.get(Parent, pid)
            cfg = await SubscriptionService.get_settings(db)
            order = await PaymentService().create_order(db, p, cfg)
            token = order.access_token

        async with client() as c:
            assert (await c.post(f"/pay/{token}/done")).status_code == 200
            parents = (await c.get("/api/parents", headers=ADMIN)).json()
            me = next(x for x in parents if x["id"] == pid)
            assert "faol" in me["subscription_status"].lower()
            # Sahifa qayta ochilganda "to'langan" deb ko'rsatiladi
            assert "lov qilingan" in (await c.get(f"/pay/{token}")).text

    asyncio.run(run())
