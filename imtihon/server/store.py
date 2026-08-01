"""In-memory store for IMTIHON — maktab imtihon jadvali."""

from __future__ import annotations

import secrets
import uuid
from datetime import date, datetime, timedelta, timezone
from typing import Any


EXAM_TYPES = ["yozma", "ogzaki", "test", "amaliy"]

TYPE_LABELS = {
    "yozma": "Yozma",
    "ogzaki": "Og‘zaki",
    "test": "Test",
    "amaliy": "Amaliy",
}

STATUSES = ["rejalashtirilgan", "yakunlangan"]

STATUS_LABELS = {
    "rejalashtirilgan": "Rejalashtirilgan",
    "yakunlangan": "Yakunlangan",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _today() -> date:
    return datetime.now().date()


class Store:
    def __init__(self) -> None:
        self.teachers: dict[str, dict[str, Any]] = {}
        self.boards: dict[str, dict[str, Any]] = {}
        self.exams: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> teacher_id
        self._seed()

    def _seed(self) -> None:
        teacher_id = str(uuid.uuid4())
        self.teachers[teacher_id] = {
            "id": teacher_id,
            "name": "Dilshod Karimov",
            "phone": "+998901223344",
            "createdAt": _now().isoformat(),
        }
        board_id = str(uuid.uuid4())
        self.boards[board_id] = {
            "id": board_id,
            "name": "1-son maktab imtihonlari",
            "school": "1-son maktab",
            "code": "7AIMTN",
            "teacherId": teacher_id,
            "createdAt": _now().isoformat(),
        }

        today = _today()
        samples = [
            {
                "subject": "Matematika",
                "klass": "9-A",
                "examDate": (today + timedelta(days=2)).isoformat(),
                "examType": "yozma",
                "status": "rejalashtirilgan",
                "room": "301",
                "note": "Algebra + geometriya, 2 soat",
            },
            {
                "subject": "Ona tili",
                "klass": "9-A",
                "examDate": (today + timedelta(days=4)).isoformat(),
                "examType": "test",
                "status": "rejalashtirilgan",
                "room": "205",
                "note": "40 ta savol",
            },
            {
                "subject": "Ingliz tili",
                "klass": "8-B",
                "examDate": (today + timedelta(days=5)).isoformat(),
                "examType": "ogzaki",
                "status": "rejalashtirilgan",
                "room": "112",
                "note": "Speaking + listening",
            },
            {
                "subject": "Fizika",
                "klass": "10-A",
                "examDate": (today - timedelta(days=3)).isoformat(),
                "examType": "amaliy",
                "status": "yakunlangan",
                "room": "Laboratoriya",
                "note": "Tajriba ishi topshirildi",
            },
            {
                "subject": "Tarix",
                "klass": "7-A",
                "examDate": (today + timedelta(days=7)).isoformat(),
                "examType": "yozma",
                "status": "rejalashtirilgan",
                "room": "218",
                "note": "O‘zbekiston tarixi",
            },
        ]
        for sample in samples:
            eid = str(uuid.uuid4())
            created = _now()
            self.exams[eid] = {
                "id": eid,
                "boardId": board_id,
                "subject": sample["subject"],
                "klass": sample["klass"],
                "examDate": sample["examDate"],
                "examType": sample["examType"],
                "status": sample["status"],
                "room": sample["room"],
                "note": sample["note"],
                "createdAt": created.isoformat(),
                "updatedAt": created.isoformat(),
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

    def create_board(self, teacher: dict[str, Any], name: str, school: str) -> dict[str, Any]:
        board_id = str(uuid.uuid4())
        for _ in range(20):
            code = _code(6)
            if not any(b["code"] == code for b in self.boards.values()):
                break
        else:
            code = uuid.uuid4().hex[:6].upper()
        row = {
            "id": board_id,
            "name": name.strip(),
            "school": school.strip(),
            "code": code,
            "teacherId": teacher["id"],
            "createdAt": _now().isoformat(),
        }
        self.boards[board_id] = row
        return row

    def boards_for_teacher(self, teacher_id: str) -> list[dict[str, Any]]:
        return sorted(
            [b for b in self.boards.values() if b["teacherId"] == teacher_id],
            key=lambda b: b["createdAt"],
            reverse=True,
        )

    def board_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.boards.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_exams(self, board_id: str) -> list[dict[str, Any]]:
        rows = [e for e in self.exams.values() if e["boardId"] == board_id]
        rows.sort(
            key=lambda e: (
                0 if e["status"] == "rejalashtirilgan" else 1,
                e["examDate"],
                e["klass"].lower(),
                e["subject"].lower(),
            )
        )
        return rows

    def _enrich_exam(self, exam: dict[str, Any]) -> dict[str, Any]:
        today = _today().isoformat()
        return {
            **exam,
            "typeLabel": TYPE_LABELS.get(exam["examType"], exam["examType"]),
            "statusLabel": STATUS_LABELS.get(exam["status"], exam["status"]),
            "isUpcoming": exam["status"] == "rejalashtirilgan" and exam["examDate"] >= today,
            "isPast": exam["examDate"] < today or exam["status"] == "yakunlangan",
        }

    def add_exam(
        self,
        teacher: dict[str, Any],
        board_id: str,
        subject: str,
        klass: str,
        exam_date: str,
        exam_type: str,
        status: str = "rejalashtirilgan",
        room: str = "",
        note: str = "",
    ) -> dict[str, Any]:
        board = self.boards.get(board_id)
        if not board or board["teacherId"] != teacher["id"]:
            raise ValueError("Imtihon doskasi topilmadi yoki ruxsat yo‘q")

        clean_subject = subject.strip()
        clean_klass = klass.strip()
        clean_date = exam_date.strip()
        clean_type = exam_type.strip().lower()
        clean_status = status.strip().lower()
        clean_room = (room or "").strip()
        clean_note = (note or "").strip()

        if len(clean_subject) < 2:
            raise ValueError("Fan nomi juda qisqa")
        if len(clean_klass) < 1:
            raise ValueError("Sinf ko‘rsatilishi shart")
        if clean_type not in EXAM_TYPES:
            raise ValueError("Tur: yozma / ogzaki / test / amaliy")
        if clean_status not in STATUSES:
            raise ValueError("Holat: rejalashtirilgan / yakunlangan")
        if len(clean_subject) > 80:
            raise ValueError("Fan nomi 80 belgidan oshmasin")
        if len(clean_klass) > 20:
            raise ValueError("Sinf 20 belgidan oshmasin")
        if len(clean_room) > 40:
            raise ValueError("Xona 40 belgidan oshmasin")
        if len(clean_note) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")

        try:
            date.fromisoformat(clean_date)
        except ValueError as exc:
            raise ValueError("Sana YYYY-MM-DD formatida bo‘lsin") from exc

        for existing in self.exams.values():
            if (
                existing["boardId"] == board_id
                and existing["subject"].lower() == clean_subject.lower()
                and existing["klass"].lower() == clean_klass.lower()
                and existing["examDate"] == clean_date
            ):
                raise ValueError("Shu fan, sinf va sana allaqachon jadvalda bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "boardId": board_id,
            "subject": clean_subject,
            "klass": clean_klass,
            "examDate": clean_date,
            "examType": clean_type,
            "status": clean_status,
            "room": clean_room,
            "note": clean_note,
            "createdAt": now,
            "updatedAt": now,
        }
        self.exams[eid] = row
        return self._enrich_exam(row)

    def set_exam_status(
        self,
        teacher: dict[str, Any],
        exam_id: str,
        status: str,
    ) -> dict[str, Any]:
        exam = self.exams.get(exam_id)
        if not exam:
            raise ValueError("Imtihon topilmadi")
        board = self.boards.get(exam["boardId"])
        if not board or board["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError("Holat: rejalashtirilgan / yakunlangan")
        exam["status"] = clean_status
        exam["updatedAt"] = _now().isoformat()
        return self._enrich_exam(exam)

    def delete_exam(self, teacher: dict[str, Any], exam_id: str) -> None:
        exam = self.exams.get(exam_id)
        if not exam:
            raise ValueError("Imtihon topilmadi")
        board = self.boards.get(exam["boardId"])
        if not board or board["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.exams[exam_id]

    def _type_counts(self, exams: list[dict[str, Any]]) -> dict[str, int]:
        counts = {t: 0 for t in EXAM_TYPES}
        for exam in exams:
            counts[exam["examType"]] = counts.get(exam["examType"], 0) + 1
        return counts

    def _status_counts(self, exams: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for exam in exams:
            counts[exam["status"]] = counts.get(exam["status"], 0) + 1
        return counts

    def public_board_view(self, code: str) -> dict[str, Any] | None:
        board = self.board_by_code(code)
        if not board:
            return None
        teacher = self.teachers.get(board.get("teacherId", ""), {})
        exams = [self._enrich_exam(e) for e in self._sorted_exams(board["id"])]
        upcoming = sum(1 for e in exams if e["isUpcoming"])
        return {
            "board": {
                "id": board["id"],
                "name": board["name"],
                "school": board["school"],
                "code": board["code"],
                "teacherName": teacher.get("name", ""),
            },
            "exams": exams,
            "examsCount": len(exams),
            "upcomingCount": upcoming,
            "doneCount": len(exams) - upcoming,
            "types": EXAM_TYPES,
            "typeLabels": TYPE_LABELS,
            "typeCounts": self._type_counts(exams),
            "statusCounts": self._status_counts(exams),
        }

    def teacher_desk(self, teacher: dict[str, Any]) -> dict[str, Any]:
        boards = self.boards_for_teacher(teacher["id"])
        payload = []
        for board in boards:
            exams = [self._enrich_exam(e) for e in self._sorted_exams(board["id"])]
            upcoming = sum(1 for e in exams if e["isUpcoming"])
            payload.append(
                {
                    **board,
                    "exams": exams,
                    "examsCount": len(exams),
                    "upcomingCount": upcoming,
                    "doneCount": len(exams) - upcoming,
                    "typeCounts": self._type_counts(exams),
                    "statusCounts": self._status_counts(exams),
                }
            )
        return {
            "teacher": teacher,
            "boards": payload,
            "types": EXAM_TYPES,
            "typeLabels": TYPE_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
