"""Xabar matni: vaqt maktab vaqt zonasida ko'rsatilishi kerak."""
import asyncio
from datetime import datetime, timezone

from app.database import SessionLocal, init_db
from app.models.attendance import AttendanceEvent
from app.models.school import School
from app.models.student import Student
from app.services.telegram import TelegramService

# Asia/Tashkent = UTC+5
UTC_NOON = datetime(2026, 3, 10, 12, 0, tzinfo=timezone.utc)


def _student() -> Student:
    return Student(school_id=1, first_name="Ali", last_name="Karimov", class_name="5-A", card_id="001")


def test_message_uses_school_timezone():
    msg = TelegramService().attendance_msg(_student(), "in", UTC_NOON, None)
    assert "17:00" in msg
    assert "10.03.2026" in msg
    assert "kirdi" in msg


def test_message_handles_naive_datetime_from_db():
    msg = TelegramService().attendance_msg(_student(), "out", UTC_NOON.replace(tzinfo=None), None)
    assert "17:00" in msg
    assert "chiqdi" in msg


def test_event_time_survives_db_roundtrip():
    async def run():
        await init_db()
        async with SessionLocal() as db:
            school = School(name="15-maktab")
            db.add(school)
            await db.flush()
            st = _student()
            st.school_id = school.id
            st.card_id = "N001"
            db.add(st)
            await db.flush()
            att = AttendanceEvent(student_id=st.id, direction="in", card_id="N001", event_time=UTC_NOON)
            db.add(att)
            await db.commit()
            eid = att.id
        async with SessionLocal() as db:
            ev = await db.get(AttendanceEvent, eid)
            assert ev.event_time == UTC_NOON
            assert "17:00" in TelegramService().attendance_msg(_student(), "in", ev.event_time, None)

    asyncio.run(run())
