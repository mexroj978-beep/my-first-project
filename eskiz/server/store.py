"""In-memory store for ESKIZ — maktab dars jadvali."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


DAYS = [
    "Dushanba",
    "Seshanba",
    "Chorshanba",
    "Payshanba",
    "Juma",
    "Shanba",
]

SUBJECTS = [
    "Matematika",
    "Ona tili",
    "Ingliz tili",
    "Fizika",
    "Kimyo",
    "Biologiya",
    "Tarix",
    "Informatika",
    "Jismoniy tarbiya",
    "Geografiya",
]

PERIODS = list(range(1, 8))


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


class Store:
    def __init__(self) -> None:
        self.teachers: dict[str, dict[str, Any]] = {}
        self.classes: dict[str, dict[str, Any]] = {}
        self.lessons: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> teacher_id
        self._seed()

    def _seed(self) -> None:
        teacher_id = str(uuid.uuid4())
        self.teachers[teacher_id] = {
            "id": teacher_id,
            "name": "Dilnoza Karimova",
            "phone": "+998901112233",
            "createdAt": _now().isoformat(),
        }
        class_id = str(uuid.uuid4())
        self.classes[class_id] = {
            "id": class_id,
            "name": "7-A sinf",
            "school": "1-son maktab",
            "code": "7AESKZ",
            "teacherId": teacher_id,
            "createdAt": _now().isoformat(),
        }

        # day_index, period, subject, room
        sample = [
            (0, 1, "Matematika", "301"),
            (0, 2, "Ona tili", "205"),
            (0, 3, "Ingliz tili", "112"),
            (0, 4, "Informatika", "Lab-1"),
            (1, 1, "Fizika", "304"),
            (1, 2, "Matematika", "301"),
            (1, 3, "Tarix", "210"),
            (1, 4, "Jismoniy tarbiya", "Zal"),
            (2, 1, "Kimyo", "Lab-2"),
            (2, 2, "Biologiya", "308"),
            (2, 3, "Ona tili", "205"),
            (2, 4, "Geografiya", "215"),
            (3, 1, "Ingliz tili", "112"),
            (3, 2, "Matematika", "301"),
            (3, 3, "Informatika", "Lab-1"),
            (3, 4, "Tarix", "210"),
            (4, 1, "Fizika", "304"),
            (4, 2, "Ona tili", "205"),
            (4, 3, "Jismoniy tarbiya", "Zal"),
            (5, 1, "Matematika", "301"),
            (5, 2, "Geografiya", "215"),
        ]
        for day_index, period, subject, room in sample:
            lid = str(uuid.uuid4())
            self.lessons[lid] = {
                "id": lid,
                "classId": class_id,
                "day": DAYS[day_index],
                "dayIndex": day_index,
                "period": period,
                "subject": subject,
                "room": room,
                "createdAt": _now().isoformat(),
            }

    def register_teacher(self, name: str, phone: str) -> dict[str, Any]:
        teacher_id = str(uuid.uuid4())
        teacher = {
            "id": teacher_id,
            "name": name.strip(),
            "phone": phone.strip(),
            "createdAt": _now().isoformat(),
        }
        self.teachers[teacher_id] = teacher
        token = secrets.token_urlsafe(24)
        self.tokens[token] = teacher_id
        return {"token": token, "teacher": teacher}

    def teacher_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        tid = self.tokens.get(token)
        if not tid:
            return None
        return self.teachers.get(tid)

    def create_class(self, teacher: dict[str, Any], name: str, school: str) -> dict[str, Any]:
        class_id = str(uuid.uuid4())
        for _ in range(20):
            code = _code(6)
            if not any(c["code"] == code for c in self.classes.values()):
                break
        else:
            code = uuid.uuid4().hex[:6].upper()
        row = {
            "id": class_id,
            "name": name.strip(),
            "school": school.strip(),
            "code": code,
            "teacherId": teacher["id"],
            "createdAt": _now().isoformat(),
        }
        self.classes[class_id] = row
        return row

    def classes_for_teacher(self, teacher_id: str) -> list[dict[str, Any]]:
        return sorted(
            [c for c in self.classes.values() if c["teacherId"] == teacher_id],
            key=lambda c: c["createdAt"],
            reverse=True,
        )

    def lessons_for_class(self, class_id: str) -> list[dict[str, Any]]:
        rows = [lesson for lesson in self.lessons.values() if lesson["classId"] == class_id]
        return sorted(rows, key=lambda lesson: (lesson["dayIndex"], lesson["period"]))

    def add_lesson(
        self,
        teacher: dict[str, Any],
        class_id: str,
        day: str,
        period: int,
        subject: str,
        room: str,
    ) -> dict[str, Any]:
        cls = self.classes.get(class_id)
        if not cls or cls["teacherId"] != teacher["id"]:
            raise ValueError("Sinf topilmadi yoki ruxsat yo‘q")
        if day not in DAYS:
            raise ValueError("Noto‘g‘ri kun")
        if period not in PERIODS:
            raise ValueError("Dars soati 1–7 oralig‘ida bo‘lishi kerak")
        if subject not in SUBJECTS:
            raise ValueError("Noto‘g‘ri fan")
        room_clean = room.strip()
        if not room_clean:
            raise ValueError("Xona ko‘rsatilishi shart")

        day_index = DAYS.index(day)
        for existing in self.lessons.values():
            if (
                existing["classId"] == class_id
                and existing["dayIndex"] == day_index
                and existing["period"] == period
            ):
                raise ValueError(f"{day} {period}-soat band — boshqa soat tanlang")

        lid = str(uuid.uuid4())
        row = {
            "id": lid,
            "classId": class_id,
            "day": day,
            "dayIndex": day_index,
            "period": period,
            "subject": subject,
            "room": room_clean,
            "createdAt": _now().isoformat(),
        }
        self.lessons[lid] = row
        return row

    def delete_lesson(self, teacher: dict[str, Any], lesson_id: str) -> None:
        lesson = self.lessons.get(lesson_id)
        if not lesson:
            raise ValueError("Dars topilmadi")
        cls = self.classes.get(lesson["classId"])
        if not cls or cls["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.lessons[lesson_id]

    def class_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.classes.values():
            if row["code"] == needle:
                return row
        return None

    def public_class_view(self, code: str) -> dict[str, Any] | None:
        cls = self.class_by_code(code)
        if not cls:
            return None
        teacher = self.teachers.get(cls.get("teacherId", ""), {})
        lessons = self.lessons_for_class(cls["id"])
        grid: dict[str, dict[str, Any | None]] = {
            day: {str(period): None for period in PERIODS} for day in DAYS
        }
        for lesson in lessons:
            grid[lesson["day"]][str(lesson["period"])] = {
                "id": lesson["id"],
                "subject": lesson["subject"],
                "room": lesson["room"],
            }
        return {
            "class": {
                "id": cls["id"],
                "name": cls["name"],
                "school": cls["school"],
                "code": cls["code"],
                "teacherName": teacher.get("name", ""),
            },
            "days": DAYS,
            "periods": PERIODS,
            "lessons": lessons,
            "grid": grid,
            "lessonsCount": len(lessons),
        }

    def teacher_desk(self, teacher: dict[str, Any]) -> dict[str, Any]:
        classes = self.classes_for_teacher(teacher["id"])
        class_payload = []
        for cls in classes:
            lessons = self.lessons_for_class(cls["id"])
            class_payload.append({**cls, "lessons": lessons, "lessonsCount": len(lessons)})
        return {
            "teacher": teacher,
            "classes": class_payload,
            "days": DAYS,
            "periods": PERIODS,
            "subjects": SUBJECTS,
        }


store = Store()
