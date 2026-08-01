"""Obuna holati: bazadan qayta o'qilgan sanalar bilan ham ishlashi kerak."""
import asyncio
from datetime import timedelta

from app.database import SessionLocal, init_db
from app.models.parent import Parent
from app.services.subscription import SubscriptionService
from app.utils.timeutil import utcnow


async def _new_parent(**kw) -> int:
    await init_db()
    async with SessionLocal() as db:
        p = Parent(full_name="Test Ota", **kw)
        db.add(p)
        await db.commit()
        return p.id


async def _status_after_reload(pid: int) -> dict:
    """Yangi sessiya = bazadan o'qish (SQLite tzinfo ni saqlamaydi)."""
    async with SessionLocal() as db:
        p = await db.get(Parent, pid)
        cfg = await SubscriptionService.get_settings(db)
        return SubscriptionService.status(p, cfg)


def test_datetimes_from_db_are_timezone_aware():
    async def run():
        pid = await _new_parent(telegram_chat_id=1001, bot_registered_at=utcnow())
        async with SessionLocal() as db:
            p = await db.get(Parent, pid)
            assert p.bot_registered_at.tzinfo is not None

    asyncio.run(run())


def test_trial_status_after_reload():
    async def run():
        pid = await _new_parent(telegram_chat_id=1002, bot_registered_at=utcnow())
        st = await _status_after_reload(pid)
        assert st["code"] == "trial"
        assert st["notify"] is True

    asyncio.run(run())


def test_expired_status_after_reload():
    async def run():
        pid = await _new_parent(telegram_chat_id=1003, bot_registered_at=utcnow() - timedelta(days=30))
        st = await _status_after_reload(pid)
        assert st["code"] == "expired"
        assert st["notify"] is False

    asyncio.run(run())


def test_active_status_after_activate_and_reload():
    async def run():
        pid = await _new_parent(telegram_chat_id=1004, bot_registered_at=utcnow() - timedelta(days=30))
        async with SessionLocal() as db:
            p = await db.get(Parent, pid)
            cfg = await SubscriptionService.get_settings(db)
            await SubscriptionService.activate(db, p, cfg)
        st = await _status_after_reload(pid)
        assert st["code"] == "active"
        assert st["notify"] is True

    asyncio.run(run())


def test_activate_twice_extends_period():
    async def run():
        pid = await _new_parent(telegram_chat_id=1005, bot_registered_at=utcnow())
        for _ in range(2):
            async with SessionLocal() as db:
                p = await db.get(Parent, pid)
                cfg = await SubscriptionService.get_settings(db)
                await SubscriptionService.activate(db, p, cfg)
        async with SessionLocal() as db:
            p = await db.get(Parent, pid)
            assert p.subscription_until > utcnow() + timedelta(days=55)

    asyncio.run(run())


def test_parent_without_telegram_is_waiting():
    async def run():
        pid = await _new_parent()
        st = await _status_after_reload(pid)
        assert st["code"] == "waiting"
        assert st["notify"] is False

    asyncio.run(run())
