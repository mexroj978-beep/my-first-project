"""In-memory store for YOQLAMA — maktab yo‘qlama (davomat)."""

from __future__ import annotations

import secrets
import uuid
from datetime import date, datetime, timedelta, timezone
from typing import Any


STATUSES = ["keldi", "kelmadi", "kechikdi"]

STATUS_LABELS = {
    "keldi": "Keldi",
    "kelmadi": "Kelmadi",
    "kechikdi": "Kechikdi",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


class Store:
    def __init__(self) -> None:
        self.teachers: dict[str, dict[str, Any]] = {}
        self.classes: dict[str, dict[str, Any]] = {}
        self.students: dict[str, dict[str, Any]] = {}
        # attendance_id -> {id, classId, studentId, date, status, note, createdAt}
        self.records: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> teacher_id
        self._seed()

    def _seed(self) -> None:
        teacher_id = str(uuid.uuid4())
        self.teachers[teacher_id] = {
            "id": teacher_id,
            "name": "Shahlo Rahimova",
            "phone": "+998901112244",
            "createdAt": _now().isoformat(),
        }
        class_id = str(uuid.uuid4())
        self.classes[class_id] = {
            "id": class_id,
            "name": "7-A sinf",
            "school": "1-son maktab",
            "code": "7AYQMA",
            "teacherId": teacher_id,
            "createdAt": _now().isoformat(),
        }

        names = [
            "Ali Valiyev",
            "Madina Karimova",
            "Jasur Toshpulatov",
            "Sevinch Yusupova",
            "Bobur Ergashev",
            "Dilnoza Saidova",
        ]
        student_ids: list[str] = []
        for idx, name in enumerate(names, start=1):
            sid = str(uuid.uuid4())
            student_ids.append(sid)
            self.students[sid] = {
                "id": sid,
                "classId": class_id,
                "name": name,
                "number": idx,
                "createdAt": _now().isoformat(),
            }

        today = date.today()
        # So‘nggi 3 kun uchun namuna yo‘qlama
        sample_days = [today - timedelta(days=offset) for offset in (2, 1, 0)]
        pattern = [
            # day offset index -> student number statuses
            {1: "keldi", 2: "keldi", 3: "kechikdi", 4: "keldi", 5: "kelmadi", 6: "keldi"},
            {1: "keldi", 2: "keldi", 3: "keldi", 4: "keldi", 5: "keldi", 6: "kechikdi"},
            {1: "keldi", 2: "kelmadi", 3: "keldi", 4: "keldi", 5: "keldi", 6: "keldi"},
        ]
        for day, statuses in zip(sample_days, pattern):
            for sid in student_ids:
                student = self.students[sid]
                status = statuses[student["number"]]
                rid = str(uuid.uuid4())
                self.records[rid] = {
                    "id": rid,
                    "classId": class_id,
                    "studentId": sid,
                    "date": day.isoformat(),
                    "status": status,
                    "note": "",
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
        return sorted(rows, key=lambda s: (s["number"], s["name"]))

    def add_student(
        self,
        teacher: dict[str, Any],
        class_id: str,
        name: str,
        number: int | None = None,
    ) -> dict[str, Any]:
        cls = self.classes.get(class_id)
        if not cls or cls["teacherId"] != teacher["id"]:
            raise ValueError("Sinf topilmadi yoki ruxsat yo‘q")
        clean = name.strip()
        if len(clean) < 2:
            raise ValueError("O‘quvchi ismi juda qisqa")
        existing = self.students_for_class(class_id)
        if number is None:
            number = (max((s["number"] for s in existing), default=0) + 1)
        if number < 1 or number > 60:
            raise ValueError("Tartib raqami 1–60 oralig‘ida bo‘lishi kerak")
        if any(s["number"] == number for s in existing):
            raise ValueError(f"{number}-raqam band — boshqa raqam tanlang")
        sid = str(uuid.uuid4())
        row = {
            "id": sid,
            "classId": class_id,
            "name": clean,
            "number": number,
            "createdAt": _now().isoformat(),
        }
        self.students[sid] = row
        return row

    def delete_student(self, teacher: dict[str, Any], student_id: str) -> None:
        student = self.students.get(student_id)
        if not student:
            raise ValueError("O‘quvchi topilmadi")
        cls = self.classes.get(student["classId"])
        if not cls or cls["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.students[student_id]
        # Bog‘liq yo‘qlama yozuvlarini ham o‘chirish
        for rid in [r["id"] for r in self.records.values() if r["studentId"] == student_id]:
            del self.records[rid]

    def _parse_date(self, value: str) -> str:
        try:
            return date.fromisoformat(value.strip()).isoformat()
        except ValueError as exc:
            raise ValueError("Sana YYYY-MM-DD formatida bo‘lishi kerak") from exc

    def mark_attendance(
        self,
        teacher: dict[str, Any],
        class_id: str,
        day: str,
        marks: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        cls = self.classes.get(class_id)
        if not cls or cls["teacherId"] != teacher["id"]:
            raise ValueError("Sinf topilmadi yoki ruxsat yo‘q")
        day_iso = self._parse_date(day)
        students = {s["id"]: s for s in self.students_for_class(class_id)}
        if not students:
            raise ValueError("Avval o‘quvchi qo‘shing")
        if not marks:
            raise ValueError("Kamida bitta belgi kerak")

        saved: list[dict[str, Any]] = []
        for mark in marks:
            student_id = str(mark.get("studentId", ""))
            status = str(mark.get("status", "")).strip().lower()
            note = str(mark.get("note", "") or "").strip()[:120]
            if student_id not in students:
                raise ValueError("O‘quvchi ushbu sinfga tegishli emas")
            if status not in STATUSES:
                raise ValueError("Holat: keldi / kelmadi / kechikdi")

            existing = next(
                (
                    r
                    for r in self.records.values()
                    if r["classId"] == class_id
                    and r["studentId"] == student_id
                    and r["date"] == day_iso
                ),
                None,
            )
            if existing:
                existing["status"] = status
                existing["note"] = note
                saved.append(existing)
            else:
                rid = str(uuid.uuid4())
                row = {
                    "id": rid,
                    "classId": class_id,
                    "studentId": student_id,
                    "date": day_iso,
                    "status": status,
                    "note": note,
                    "createdAt": _now().isoformat(),
                }
                self.records[rid] = row
                saved.append(row)
        return saved

    def records_for_class(self, class_id: str) -> list[dict[str, Any]]:
        rows = [r for r in self.records.values() if r["classId"] == class_id]
        return sorted(rows, key=lambda r: (r["date"], r["studentId"]), reverse=True)

    def class_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.classes.values():
            if row["code"] == needle:
                return row
        return None

    def _summary_for_records(
        self,
        students: list[dict[str, Any]],
        records: list[dict[str, Any]],
    ) -> dict[str, Any]:
        by_date: dict[str, list[dict[str, Any]]] = {}
        student_map = {s["id"]: s for s in students}
        for record in records:
            student = student_map.get(record["studentId"])
            if not student:
                continue
            by_date.setdefault(record["date"], []).append(
                {
                    "studentId": student["id"],
                    "name": student["name"],
                    "number": student["number"],
                    "status": record["status"],
                    "statusLabel": STATUS_LABELS.get(record["status"], record["status"]),
                    "note": record.get("note", ""),
                }
            )

        days = []
        for day in sorted(by_date.keys(), reverse=True):
            marks = sorted(by_date[day], key=lambda m: m["number"])
            counts = {s: 0 for s in STATUSES}
            for mark in marks:
                counts[mark["status"]] = counts.get(mark["status"], 0) + 1
            days.append(
                {
                    "date": day,
                    "marks": marks,
                    "counts": counts,
                    "total": len(marks),
                }
            )

        totals = {s: 0 for s in STATUSES}
        for record in records:
            if record["studentId"] in student_map:
                totals[record["status"]] = totals.get(record["status"], 0) + 1

        return {"days": days, "totals": totals, "recordsCount": len(records)}

    def public_class_view(self, code: str) -> dict[str, Any] | None:
        cls = self.class_by_code(code)
        if not cls:
            return None
        teacher = self.teachers.get(cls.get("teacherId", ""), {})
        students = self.students_for_class(cls["id"])
        records = self.records_for_class(cls["id"])
        summary = self._summary_for_records(students, records)
        return {
            "class": {
                "id": cls["id"],
                "name": cls["name"],
                "school": cls["school"],
                "code": cls["code"],
                "teacherName": teacher.get("name", ""),
            },
            "students": students,
            "studentsCount": len(students),
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            **summary,
        }

    def teacher_desk(self, teacher: dict[str, Any]) -> dict[str, Any]:
        classes = self.classes_for_teacher(teacher["id"])
        class_payload = []
        for cls in classes:
            students = self.students_for_class(cls["id"])
            records = self.records_for_class(cls["id"])
            summary = self._summary_for_records(students, records)
            class_payload.append(
                {
                    **cls,
                    "students": students,
                    "studentsCount": len(students),
                    "recordsCount": summary["recordsCount"],
                    "days": summary["days"][:7],
                    "totals": summary["totals"],
                }
            )
        return {
            "teacher": teacher,
            "classes": class_payload,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "today": date.today().isoformat(),
        }


store = Store()
