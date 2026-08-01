"""Testlar uchun vaqtinchalik SQLite bazasi."""
import asyncio
import os
import tempfile

_TMP = tempfile.mkdtemp(prefix="xabarnoma-test-")
os.environ["DATABASE_URL"] = f"sqlite+aiosqlite:///{_TMP}/test.db"
os.environ["ADMIN_API_KEY"] = "test-admin-key"
os.environ["WEBHOOK_SECRET"] = "test-webhook-secret"
os.environ["TELEGRAM_BOT_TOKEN"] = ""
os.environ["TURNSTILE_IP_WHITELIST"] = ""

import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def clean_engine():
    """Har bir test o'z hodisa siklida ishlaydi — ulanishlarni qayta ishlatmaymiz."""
    yield
    from app.database import engine

    asyncio.run(engine.dispose())
