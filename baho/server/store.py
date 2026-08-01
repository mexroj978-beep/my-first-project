"""In-memory store for BAHO grade journal."""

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

VALID_SCORES = (2, 3, 4, 5)


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 5) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


class Store:
    def __init__(self) -> None:
        self.teachers: dict[str, dict[str, Any]] = {}
        self.classes: dict[str, dict[str, Any]] = {}
        self.students: dict[str, dict[str, Any]] = {}
        self.grades: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> teacher_id
        self._seed()

    def _seed(self) -> None:
        teacher_id = str(uuid.uuid4())
        self.teachers[teacher_id] = {
            "id": teacher_id,
            "name": "Sardor Aliyev",
            "phone": "+998901112233",
            "createdAt": _now().isoformat(),
        }
        class_id = str(uuid.uuid4())
        self.classes[class_id] = {
            "id": class_id,
            "name": "7-A sinf",
            "school": "1-son maktab",
            "code": "7ABAHO",
            "teacherId": teacher_id,
            "createdAt": _now().isoformat(),
        }

        demo_students = [
            ("ALI7A", "Ali Valiyev"),
            ("MAL7A", "Malika Saidova"),
            ("JAS7A", "Jasur Karimov"),
        ]
        today = date.today()
        sample_grades = [
            ("Matematika", 5, "Nazorat ishi", 0),
            ("Ingliz tili", 4, "Og‘zaki javob", 1),
            ("Informatika", 5, "Amaliy ish", 2),
            ("Fizika", 3, "Uy vazifasi", 3),
        ]

        for code, name in demo_students:
            sid = str(uuid.uuid4())
            self.students[sid] = {
                "id": sid,
                "classId": class_id,
                "name": name,
                "code": code,
                "createdAt": _now().isoformat(),
            }
            for subject, score, note, days_ago in sample_grades:
                gid = str(uuid.uuid4())
                # Slight variation per student
                adj = 0 if code == "ALI7A" else (-1 if code == "JAS7A" and score > 2 else 0)
                final = max(2, min(5, score + adj))
                self.grades[gid] = {
                    "id": gid,
                    "studentId": sid,
                    "classId": class_id,
                    "subject": subject,
                    "score": final,
                    "note": note,
                    "date": (today - timedelta(days=days_ago)).isoformat(),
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

    def students_for_class(self, class_id: str) -> list[dict[str, Any]]:
        rows = [s for s in self.students.values() if s["classId"] == class_id]
        return sorted(rows, key=lambda s: s["name"])

    def add_student(
        self,
        teacher: dict[str, Any],
        class_id: str,
        name: str,
        code: str | None = None,
    ) -> dict[str, Any]:
        cls = self.classes.get(class_id)
        if not cls or cls["teacherId"] != teacher["id"]:
            raise ValueError("Sinf topilmadi yoki ruxsat yo‘q")
        raw = (code or _code()).strip().upper()
        if not raw or len(raw) < 4:
            raise ValueError("O‘quvchi kodi kamida 4 belgi bo‘lishi kerak")
        if any(s["code"] == raw for s in self.students.values()):
            raise ValueError("Bu kod band — boshqa kod tanlang")
        sid = str(uuid.uuid4())
        row = {
            "id": sid,
            "classId": class_id,
            "name": name.strip(),
            "code": raw,
            "createdAt": _now().isoformat(),
        }
        self.students[sid] = row
        return row

    def add_grade(
        self,
        teacher: dict[str, Any],
        student_id: str,
        subject: str,
        score: int,
        note: str,
        grade_date: str,
    ) -> dict[str, Any]:
        student = self.students.get(student_id)
        if not student:
            raise ValueError("O‘quvchi topilmadi")
        cls = self.classes.get(student["classId"])
        if not cls or cls["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        if subject not in SUBJECTS:
            raise ValueError("Noto‘g‘ri fan")
        if score not in VALID_SCORES:
            raise ValueError("Baho 2, 3, 4 yoki 5 bo‘lishi kerak")
        try:
            date.fromisoformat(grade_date)
        except ValueError as exc:
            raise ValueError("Sana formati YYYY-MM-DD bo‘lishi kerak") from exc
        gid = str(uuid.uuid4())
        row = {
            "id": gid,
            "studentId": student_id,
            "classId": student["classId"],
            "subject": subject,
            "score": score,
            "note": note.strip(),
            "date": grade_date,
            "createdAt": _now().isoformat(),
        }
        self.grades[gid] = row
        return row

    def grades_for_student(self, student_id: str) -> list[dict[str, Any]]:
        rows = [g for g in self.grades.values() if g["studentId"] == student_id]
        return sorted(rows, key=lambda g: (g["date"], g["createdAt"]), reverse=True)

    def grades_for_class(self, class_id: str) -> list[dict[str, Any]]:
        rows = [g for g in self.grades.values() if g["classId"] == class_id]
        return sorted(rows, key=lambda g: (g["date"], g["createdAt"]), reverse=True)

    def student_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.students.values():
            if row["code"] == needle:
                return row
        return None

    def public_student_view(self, code: str) -> dict[str, Any] | None:
        student = self.student_by_code(code)
        if not student:
            return None
        cls = self.classes.get(student["classId"], {})
        teacher = self.teachers.get(cls.get("teacherId", ""), {})
        grades = self.grades_for_student(student["id"])
        avg = round(sum(g["score"] for g in grades) / len(grades), 2) if grades else None
        by_subject: dict[str, list[int]] = {}
        for g in grades:
            by_subject.setdefault(g["subject"], []).append(g["score"])
        averages = {
            subject: round(sum(scores) / len(scores), 2)
            for subject, scores in sorted(by_subject.items())
        }
        return {
            "student": {
                "id": student["id"],
                "name": student["name"],
                "code": student["code"],
            },
            "class": {
                "id": cls.get("id"),
                "name": cls.get("name", ""),
                "school": cls.get("school", ""),
                "code": cls.get("code", ""),
                "teacherName": teacher.get("name", ""),
            },
            "grades": grades,
            "average": avg,
            "averagesBySubject": averages,
        }

    def teacher_desk(self, teacher: dict[str, Any]) -> dict[str, Any]:
        classes = self.classes_for_teacher(teacher["id"])
        class_payload = []
        for cls in classes:
            students = self.students_for_class(cls["id"])
            class_payload.append(
                {
                    **cls,
                    "students": students,
                    "gradesCount": len(self.grades_for_class(cls["id"])),
                }
            )
        return {"teacher": teacher, "classes": class_payload}


store = Store()
