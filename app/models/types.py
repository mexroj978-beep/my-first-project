"""Umumiy ustun turlari."""
from datetime import datetime

from sqlalchemy import DateTime
from sqlalchemy.types import TypeDecorator

from app.utils.timeutil import as_utc


class UtcDateTime(TypeDecorator):
    """Bazaga UTC da yozadi, o'qishda har doim tzinfo=UTC bilan qaytaradi.

    SQLite vaqt zonasini saqlamaydi — usiz bazadan o'qilgan naive sanani
    aware sana bilan solishtirganda TypeError chiqadi.
    """

    impl = DateTime(timezone=True)
    cache_ok = True

    def process_bind_param(self, value: datetime | None, dialect) -> datetime | None:
        return as_utc(value)

    def process_result_value(self, value: datetime | None, dialect) -> datetime | None:
        return as_utc(value)
