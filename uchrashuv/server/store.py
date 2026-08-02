"""In-memory store for UCHRASHUV — ota-ona uchrashuvlari."""

from __future__ import annotations

import secrets
import uuid
from datetime import date, datetime, timezone
from typing import Any


KINDS = ["umumiy", "shaxsiy", "fan", "tarbiya", "imtihon"]

KIND_LABELS = {
    "umumiy": "Umumiy yig‘ilish",
    "shaxsiy": "Shaxsiy suhbat",
    "fan": "Fan maslahati",
    "tarbiya": "Tarbiya",
    "imtihon": "Imtihon natijasi",
}

STATUSES = ["ochiq", "band", "bekor"]

STATUS_LABELS = {
    "ochiq": "Ochiq",
    "band": "Band",
    "bekor": "Bekor",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _parse_time(value: str) -> tuple[int, int]:
    parts = value.strip().split(":")
    if len(parts) != 2:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
    hour_s, minute_s = parts
    if not (hour_s.isdigit() and minute_s.isdigit()):
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
    hour, minute = int(hour_s), int(minute_s)
    if hour < 0 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
    return hour, minute


def _norm_time(value: str) -> str:
    hour, minute = _parse_time(value)
    return f"{hour:02d}:{minute:02d}"


def _norm_date(value: str) -> str:
    clean = value.strip()
    try:
        parsed = date.fromisoformat(clean)
    except ValueError as exc:
        raise ValueError("Sana YYYY-MM-DD formatida bo‘lsin") from exc
    return parsed.isoformat()


class Store:
    def __init__(self) -> None:
        self.teachers: dict[str, dict[str, Any]] = {}
        self.boards: dict[str, dict[str, Any]] = {}
        self.meetings: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> teacher_id
        self._seed()

    def _seed(self) -> None:
        teacher_id = str(uuid.uuid4())
        self.teachers[teacher_id] = {
            "id": teacher_id,
            "name": "Nilufar Qodirova",
            "phone": "+998901112244",
            "createdAt": _now().isoformat(),
        }
        board_id = str(uuid.uuid4())
        self.boards[board_id] = {
            "id": board_id,
            "name": "7-A ota-ona uchrashuvlari",
            "school": "1-son maktab",
            "code": "7AUCHR",
            "term": "2025–2026",
            "status": "ochiq",
            "teacherId": teacher_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "title": "Chorak yakuni yig‘ilishi",
                "kind": "umumiy",
                "meetDate": "2026-08-12",
                "meetTime": "17:00",
                "durationMins": 60,
                "room": "Akt zal",
                "teacherName": "N. Qodirova",
                "status": "ochiq",
                "note": "Barcha ota-onalar",
            },
            {
                "title": "Matematika bo‘yicha suhbat",
                "kind": "fan",
                "meetDate": "2026-08-13",
                "meetTime": "15:30",
                "durationMins": 20,
                "room": "Kabinet 14",
                "teacherName": "A. Karimov",
                "status": "ochiq",
                "note": "Uy vazifasi va baholar",
            },
            {
                "title": "Individual suhbat",
                "kind": "shaxsiy",
                "meetDate": "2026-08-14",
                "meetTime": "16:00",
                "durationMins": 15,
                "room": "Kabinet 7",
                "teacherName": "N. Qodirova",
                "status": "band",
                "note": "Oldindan band qilingan",
            },
            {
                "title": "Tarbiya suhbati",
                "kind": "tarbiya",
                "meetDate": "2026-08-15",
                "meetTime": "14:45",
                "durationMins": 25,
                "room": "Kabinet 3",
                "teacherName": "S. Usmonova",
                "status": "ochiq",
                "note": "",
            },
            {
                "title": "Imtihon natijalari",
                "kind": "imtihon",
                "meetDate": "2026-08-18",
                "meetTime": "16:30",
                "durationMins": 40,
                "room": "Kabinet 11",
                "teacherName": "B. Toshmatov",
                "status": "bekor",
                "note": "Keyingi haftaga ko‘chirildi",
            },
        ]
        for sample in samples:
            mid = str(uuid.uuid4())
            created = _now()
            self.meetings[mid] = {
                "id": mid,
                "boardId": board_id,
                "title": sample["title"],
                "kind": sample["kind"],
                "meetDate": sample["meetDate"],
                "meetTime": sample["meetTime"],
                "durationMins": sample["durationMins"],
                "room": sample["room"],
                "teacherName": sample["teacherName"],
                "status": sample["status"],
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

    def create_board(
        self,
        teacher: dict[str, Any],
        name: str,
        school: str,
        term: str = "",
    ) -> dict[str, Any]:
        clean_term = (term or "").strip()
        if len(clean_term) > 40:
            raise ValueError("Chorak / muddat 40 belgidan oshmasin")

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
            "term": clean_term,
            "status": "ochiq",
            "teacherId": teacher["id"],
            "createdAt": _now().isoformat(),
        }
        self.boards[board_id] = row
        return self._enrich_board(row)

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

    def _sorted_meetings(self, board_id: str) -> list[dict[str, Any]]:
        rows = [m for m in self.meetings.values() if m["boardId"] == board_id]
        rows.sort(
            key=lambda m: (
                m["meetDate"],
                m["meetTime"],
                m["title"].lower(),
            )
        )
        return rows

    def _enrich_board(self, board: dict[str, Any]) -> dict[str, Any]:
        return {
            **board,
            "statusLabel": STATUS_LABELS.get(board["status"], board["status"]),
        }

    def _enrich_meeting(self, meeting: dict[str, Any]) -> dict[str, Any]:
        return {
            **meeting,
            "kindLabel": KIND_LABELS.get(meeting["kind"], meeting["kind"]),
            "statusLabel": STATUS_LABELS.get(meeting["status"], meeting["status"]),
            "isOpen": meeting["status"] == "ochiq",
        }

    def add_meeting(
        self,
        teacher: dict[str, Any],
        board_id: str,
        title: str,
        kind: str,
        meet_date: str,
        meet_time: str,
        duration_mins: int = 20,
        room: str = "",
        teacher_name: str = "",
        status: str = "ochiq",
        note: str = "",
    ) -> dict[str, Any]:
        board = self.boards.get(board_id)
        if not board or board["teacherId"] != teacher["id"]:
            raise ValueError("Jadval topilmadi yoki ruxsat yo‘q")

        clean_title = title.strip()
        clean_kind = kind.strip().lower()
        clean_status = status.strip().lower()
        clean_room = (room or "").strip()
        clean_teacher = (teacher_name or "").strip()
        clean_note = (note or "").strip()

        if len(clean_title) < 2:
            raise ValueError("Uchrashuv nomi juda qisqa")
        if len(clean_title) > 100:
            raise ValueError("Uchrashuv nomi 100 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError("Tur: umumiy / shaxsiy / fan / tarbiya / imtihon")
        if clean_status not in STATUSES:
            raise ValueError("Holat: ochiq / band / bekor")
        if len(clean_room) > 80:
            raise ValueError("Xona 80 belgidan oshmasin")
        if len(clean_teacher) > 80:
            raise ValueError("O‘qituvchi 80 belgidan oshmasin")
        if len(clean_note) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")
        if duration_mins < 5 or duration_mins > 180:
            raise ValueError("Davomiylik 5–180 daqiqa oralig‘ida bo‘lsin")

        clean_date = _norm_date(meet_date)
        clean_time = _norm_time(meet_time)

        for existing in self.meetings.values():
            if (
                existing["boardId"] == board_id
                and existing["meetDate"] == clean_date
                and existing["meetTime"] == clean_time
                and existing["title"].lower() == clean_title.lower()
            ):
                raise ValueError("Shu uchrashuv, sana va vaqt allaqachon bor")

        mid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": mid,
            "boardId": board_id,
            "title": clean_title,
            "kind": clean_kind,
            "meetDate": clean_date,
            "meetTime": clean_time,
            "durationMins": int(duration_mins),
            "room": clean_room,
            "teacherName": clean_teacher,
            "status": clean_status,
            "note": clean_note,
            "createdAt": now,
            "updatedAt": now,
        }
        self.meetings[mid] = row
        return self._enrich_meeting(row)

    def set_meeting_status(
        self,
        teacher: dict[str, Any],
        meeting_id: str,
        status: str,
    ) -> dict[str, Any]:
        meeting = self.meetings.get(meeting_id)
        if not meeting:
            raise ValueError("Uchrashuv topilmadi")
        board = self.boards.get(meeting["boardId"])
        if not board or board["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError("Holat: ochiq / band / bekor")
        meeting["status"] = clean_status
        meeting["updatedAt"] = _now().isoformat()
        return self._enrich_meeting(meeting)

    def delete_meeting(self, teacher: dict[str, Any], meeting_id: str) -> None:
        meeting = self.meetings.get(meeting_id)
        if not meeting:
            raise ValueError("Uchrashuv topilmadi")
        board = self.boards.get(meeting["boardId"])
        if not board or board["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.meetings[meeting_id]

    def _kind_counts(self, meetings: list[dict[str, Any]]) -> dict[str, int]:
        counts = {k: 0 for k in KINDS}
        for meeting in meetings:
            counts[meeting["kind"]] = counts.get(meeting["kind"], 0) + 1
        return counts

    def _status_counts(self, meetings: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for meeting in meetings:
            counts[meeting["status"]] = counts.get(meeting["status"], 0) + 1
        return counts

    def public_board_view(self, code: str) -> dict[str, Any] | None:
        board = self.board_by_code(code)
        if not board:
            return None
        teacher = self.teachers.get(board.get("teacherId", ""), {})
        meetings = [self._enrich_meeting(m) for m in self._sorted_meetings(board["id"])]
        open_count = sum(1 for m in meetings if m["isOpen"])
        enriched = self._enrich_board(board)
        return {
            "board": {
                "id": enriched["id"],
                "name": enriched["name"],
                "school": enriched["school"],
                "code": enriched["code"],
                "term": enriched["term"],
                "status": enriched["status"],
                "statusLabel": enriched["statusLabel"],
                "teacherName": teacher.get("name", ""),
            },
            "meetings": meetings,
            "meetingsCount": len(meetings),
            "openCount": open_count,
            "bookedCount": sum(1 for m in meetings if m["status"] == "band"),
            "cancelledCount": sum(1 for m in meetings if m["status"] == "bekor"),
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "kindCounts": self._kind_counts(meetings),
            "statusCounts": self._status_counts(meetings),
        }

    def teacher_desk(self, teacher: dict[str, Any]) -> dict[str, Any]:
        boards = self.boards_for_teacher(teacher["id"])
        payload = []
        for board in boards:
            meetings = [
                self._enrich_meeting(m) for m in self._sorted_meetings(board["id"])
            ]
            open_count = sum(1 for m in meetings if m["isOpen"])
            enriched = self._enrich_board(board)
            payload.append(
                {
                    **enriched,
                    "meetings": meetings,
                    "meetingsCount": len(meetings),
                    "openCount": open_count,
                    "bookedCount": sum(1 for m in meetings if m["status"] == "band"),
                    "cancelledCount": sum(
                        1 for m in meetings if m["status"] == "bekor"
                    ),
                    "kindCounts": self._kind_counts(meetings),
                    "statusCounts": self._status_counts(meetings),
                }
            )
        return {
            "teacher": teacher,
            "boards": payload,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
