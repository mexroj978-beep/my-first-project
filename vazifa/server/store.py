"""In-memory store for VAZIFA homework app."""

from __future__ import annotations

import secrets
import uuid
from datetime import date, datetime, timedelta, timezone
from typing import Any


SUBJECTS = [
    "Matematika",
    "Ona tili",
    "Ingliz tili",
    "Fizika",
    "Kimyo",
    "Biologiya",
    "Tarix",
    "Informatika",
]


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


class Store:
    def __init__(self) -> None:
        self.teachers: dict[str, dict[str, Any]] = {}
        self.classes: dict[str, dict[str, Any]] = {}
        self.assignments: dict[str, dict[str, Any]] = {}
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
            "code": "7ADEMO",
            "teacherId": teacher_id,
            "createdAt": _now().isoformat(),
        }
        today = date.today()
        samples = [
            {
                "subject": "Matematika",
                "title": "Kasrlar ustida amallar",
                "description": "Darslikdagi 45–52-mashqlar. Javoblarni daftariga yozing.",
                "dueDate": (today + timedelta(days=1)).isoformat(),
            },
            {
                "subject": "Ingliz tili",
                "title": "Unit 4 vocabulary",
                "description": "Yangi so‘zlarni yodlang va 5 ta gap tuzing.",
                "dueDate": (today + timedelta(days=2)).isoformat(),
            },
            {
                "subject": "Informatika",
                "title": "Python: o‘zgaruvchilar",
                "description": "3 ta oddiy dastur yozing (kalkulyator, ism chiqarish, yosh hisoblash).",
                "dueDate": (today + timedelta(days=3)).isoformat(),
            },
        ]
        for item in samples:
            aid = str(uuid.uuid4())
            self.assignments[aid] = {
                "id": aid,
                "classId": class_id,
                "createdAt": _now().isoformat(),
                **item,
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
        # unique code
        for _ in range(20):
            code = _code()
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

    def class_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.classes.values():
            if row["code"] == needle:
                return row
        return None

    def create_assignment(
        self,
        teacher: dict[str, Any],
        class_id: str,
        subject: str,
        title: str,
        description: str,
        due_date: str,
    ) -> dict[str, Any]:
        cls = self.classes.get(class_id)
        if not cls or cls["teacherId"] != teacher["id"]:
            raise ValueError("Sinf topilmadi yoki ruxsat yo‘q")
        if subject not in SUBJECTS:
            raise ValueError("Noto‘g‘ri fan")
        try:
            date.fromisoformat(due_date)
        except ValueError as exc:
            raise ValueError("Muddat formati YYYY-MM-DD bo‘lishi kerak") from exc
        aid = str(uuid.uuid4())
        row = {
            "id": aid,
            "classId": class_id,
            "subject": subject,
            "title": title.strip(),
            "description": description.strip(),
            "dueDate": due_date,
            "createdAt": _now().isoformat(),
        }
        self.assignments[aid] = row
        return row

    def assignments_for_class(self, class_id: str) -> list[dict[str, Any]]:
        rows = [a for a in self.assignments.values() if a["classId"] == class_id]
        return sorted(rows, key=lambda a: (a["dueDate"], a["createdAt"]))

    def public_class_view(self, code: str) -> dict[str, Any] | None:
        cls = self.class_by_code(code)
        if not cls:
            return None
        teacher = self.teachers.get(cls["teacherId"], {})
        return {
            "class": {
                "id": cls["id"],
                "name": cls["name"],
                "school": cls["school"],
                "code": cls["code"],
                "teacherName": teacher.get("name", ""),
            },
            "assignments": self.assignments_for_class(cls["id"]),
        }


store = Store()
