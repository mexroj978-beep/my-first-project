"""Vaqt bilan ishlash: hamma yerda UTC, ko'rsatishda mahalliy vaqt."""
import logging
from datetime import datetime, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from app.config import settings

log = logging.getLogger(__name__)


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def local_tz() -> ZoneInfo | timezone:
    """settings.timezone; tzdata yo'q bo'lsa UTC ga qaytadi."""
    try:
        return ZoneInfo(settings.timezone)
    except (ZoneInfoNotFoundError, ValueError):
        log.warning("Vaqt zonasi topilmadi: %s — UTC ishlatiladi", settings.timezone)
        return timezone.utc


def as_utc(dt: datetime | None) -> datetime | None:
    """Naive sanani UTC deb hisoblaydi (SQLite tzinfo ni saqlamaydi)."""
    if dt is None:
        return None
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def local_to_utc(dt: datetime | None) -> datetime | None:
    """Turniket yuborgan sana: tzinfo bo'lmasa maktab vaqt zonasi deb olinadi."""
    if dt is None:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=local_tz())
    return dt.astimezone(timezone.utc)


def to_local(dt: datetime) -> datetime:
    return as_utc(dt).astimezone(local_tz())  # type: ignore[union-attr]
