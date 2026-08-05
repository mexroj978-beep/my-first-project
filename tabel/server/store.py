"""In-memory store for TABEL — maktab xodimlari ish vaqti."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


KINDS = [
    "dars",
    "navbat",
    "yigilish",
    "maslahat",
    "ekstra",
    "boshqa",
]

KIND_LABELS = {
    "dars": "Dars",
    "navbat": "Navbatchilik",
    "yigilish": "Yig‘ilish",
    "maslahat": "Maslahat",
    "ekstra": "Qo‘shimcha ish",
    "boshqa": "Boshqa",
}

STATUSES = [
    "reja",
    "ishda",
    "kechikdi",
    "tugadi",
    "yoq",
    "tasdiqlandi",
]

STATUS_LABELS = {
    "reja": "Reja",
    "ishda": "Ishda",
    "kechikdi": "Kechikdi",
    "tugadi": "Tugadi",
    "yoq": "Yo‘q",
    "tasdiqlandi": "Tasdiqlandi",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _norm_time(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
    parts = clean.split(":")
    if len(parts) != 2:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
    try:
        hour = int(parts[0])
        minute = int(parts[1])
    except ValueError as exc:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin") from exc
    if hour < 0 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
    return f"{hour:02d}:{minute:02d}"


def _norm_date(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Sana YYYY-MM-DD formatida bo‘lsin")
    try:
        datetime.strptime(clean, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError("Sana YYYY-MM-DD formatida bo‘lsin") from exc
    return clean


def _minutes_between(start: str, end: str) -> int:
    sh, sm = (int(x) for x in start.split(":"))
    eh, em = (int(x) for x in end.split(":"))
    start_m = sh * 60 + sm
    end_m = eh * 60 + em
    if end_m < start_m:
        raise ValueError("Chiqish vaqti kirishdan oldin bo‘lmasin")
    return end_m - start_m


def _hours_label(minutes: int) -> str:
    hours = minutes // 60
    mins = minutes % 60
    if hours and mins:
        return f"{hours} soat {mins} daq"
    if hours:
        return f"{hours} soat"
    return f"{mins} daq"


class Store:
    def __init__(self) -> None:
        self.staff: dict[str, dict[str, Any]] = {}
        self.boards: dict[str, dict[str, Any]] = {}
        self.entries: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> staff_id
        self._seed()

    def _seed(self) -> None:
        staff_id = str(uuid.uuid4())
        self.staff[staff_id] = {
            "id": staff_id,
            "name": "Sevara Abdullayeva",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        board_id = str(uuid.uuid4())
        self.boards[board_id] = {
            "id": board_id,
            "name": "1-son maktab tabeli",
            "school": "1-son maktab",
            "code": "7ATABL",
            "term": "2025–2026 · avgust",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "employee": "N. Yusupova",
                "role": "Sinf rahbari",
                "kind": "dars",
                "workDate": "2026-08-05",
                "startTime": "08:00",
                "endTime": "13:30",
                "status": "tugadi",
                "detail": "7-A · matematika · 5 soat",
            },
            {
                "employee": "A. Rahimov",
                "role": "Zavuch",
                "kind": "yigilish",
                "workDate": "2026-08-05",
                "startTime": "14:00",
                "endTime": "16:00",
                "status": "tasdiqlandi",
                "detail": "Pedagogik kengash",
            },
            {
                "employee": "D. Ismoilov",
                "role": "Xo‘jalik",
                "kind": "navbat",
                "workDate": "2026-08-05",
                "startTime": "07:30",
                "endTime": "18:00",
                "status": "ishda",
                "detail": "Darvozaxona · kirish nazorati",
            },
            {
                "employee": "M. Karimova",
                "role": "Ingliz tili",
                "kind": "dars",
                "workDate": "2026-08-04",
                "startTime": "08:30",
                "endTime": "12:00",
                "status": "kechikdi",
                "detail": "15 daqiqa kech · transport",
            },
            {
                "employee": "B. Toshmatov",
                "role": "Direktor",
                "kind": "maslahat",
                "workDate": "2026-08-06",
                "startTime": "10:00",
                "endTime": "11:30",
                "status": "reja",
                "detail": "Ota-ona qabul soati",
            },
            {
                "employee": "S. Norqulov",
                "role": "Jismoniy tarbiya",
                "kind": "ekstra",
                "workDate": "2026-08-03",
                "startTime": "16:00",
                "endTime": "18:00",
                "status": "yoq",
                "detail": "Sport to‘garagi — bekor",
            },
            {
                "employee": "L. Xolmatova",
                "role": "Kutubxonachi",
                "kind": "boshqa",
                "workDate": "2026-08-05",
                "startTime": "09:00",
                "endTime": "15:00",
                "status": "tasdiqlandi",
                "detail": "Inventarizatsiya",
            },
            {
                "employee": "A. Saidov",
                "role": "Informatika",
                "kind": "dars",
                "workDate": "2026-08-07",
                "startTime": "08:00",
                "endTime": "12:30",
                "status": "reja",
                "detail": "8-B · laboratoriya",
            },
        ]
        for sample in samples:
            eid = str(uuid.uuid4())
            now = _now().isoformat()
            minutes = _minutes_between(sample["startTime"], sample["endTime"])
            self.entries[eid] = {
                "id": eid,
                "boardId": board_id,
                **sample,
                "minutes": minutes,
                "hoursLabel": _hours_label(minutes),
                "createdAt": now,
                "updatedAt": now,
            }

    def register_staff(self, name: str, phone: str) -> dict[str, Any]:
        clean_name = name.strip()
        clean_phone = phone.strip()
        if len(clean_name) < 2:
            raise ValueError("Ism juda qisqa")
        sid = str(uuid.uuid4())
        self.staff[sid] = {
            "id": sid,
            "name": clean_name,
            "phone": clean_phone,
            "createdAt": _now().isoformat(),
        }
        token = secrets.token_urlsafe(24)
        self.tokens[token] = sid
        return {"token": token, "staff": self.staff[sid]}

    def staff_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        sid = self.tokens.get(token)
        if not sid:
            return None
        return self.staff.get(sid)

    def create_board(
        self,
        staff: dict[str, Any],
        name: str,
        school: str,
        term: str = "",
    ) -> dict[str, Any]:
        clean_name = name.strip()
        clean_school = school.strip()
        clean_term = (term or "").strip()
        if len(clean_name) < 2 or len(clean_school) < 2:
            raise ValueError("Tabel va maktab nomi kerak")
        bid = str(uuid.uuid4())
        code = _code()
        while self.board_by_code(code):
            code = _code()
        row = {
            "id": bid,
            "name": clean_name,
            "school": clean_school,
            "code": code,
            "term": clean_term,
            "status": "ochiq",
            "staffId": staff["id"],
            "createdAt": _now().isoformat(),
        }
        self.boards[bid] = row
        return self._enrich_board(row)

    def boards_for_staff(self, staff_id: str) -> list[dict[str, Any]]:
        return [
            b for b in self.boards.values() if b["staffId"] == staff_id
        ]

    def board_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.boards.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_entries(self, board_id: str) -> list[dict[str, Any]]:
        rows = [e for e in self.entries.values() if e["boardId"] == board_id]
        rows.sort(
            key=lambda e: (
                e["workDate"],
                e["startTime"],
                e["employee"].lower(),
            ),
            reverse=True,
        )
        return rows

    def _enrich_board(self, board: dict[str, Any]) -> dict[str, Any]:
        return {
            **board,
            "statusLabel": "Ochiq" if board["status"] == "ochiq" else board["status"],
        }

    def _enrich_entry(self, entry: dict[str, Any]) -> dict[str, Any]:
        kind = entry.get("kind") or "dars"
        status = entry.get("status") or "reja"
        return {
            **entry,
            "kindLabel": KIND_LABELS.get(kind, kind),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isPlanned": status == "reja",
            "isWorking": status == "ishda",
            "isLate": status == "kechikdi",
            "isDone": status == "tugadi",
            "isAbsent": status == "yoq",
            "isApproved": status == "tasdiqlandi",
            "isLive": status in ("reja", "ishda", "kechikdi", "tugadi"),
        }

    def add_entry(
        self,
        staff: dict[str, Any],
        board_id: str,
        employee: str,
        role: str = "",
        kind: str = "dars",
        work_date: str = "",
        start_time: str = "",
        end_time: str = "",
        status: str = "reja",
        detail: str = "",
    ) -> dict[str, Any]:
        board = self.boards.get(board_id)
        if not board or board["staffId"] != staff["id"]:
            raise ValueError("Tabel topilmadi yoki ruxsat yo‘q")

        clean_employee = employee.strip()
        clean_role = (role or "").strip()
        clean_kind = kind.strip().lower()
        clean_status = status.strip().lower()
        clean_detail = (detail or "").strip()

        if len(clean_employee) < 2:
            raise ValueError("Xodim ismi juda qisqa")
        if len(clean_employee) > 120:
            raise ValueError("Xodim 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: dars / navbat / yigilish / "
                "maslahat / ekstra / boshqa"
            )
        if clean_role and len(clean_role) > 80:
            raise ValueError("Lavozim 80 belgidan oshmasin")
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: reja / ishda / kechikdi / "
                "tugadi / yoq / tasdiqlandi"
            )
        if len(clean_detail) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")

        clean_date = _norm_date(work_date)
        clean_start = _norm_time(start_time)
        clean_end = _norm_time(end_time)
        minutes = _minutes_between(clean_start, clean_end)

        for existing in self.entries.values():
            if (
                existing["boardId"] == board_id
                and existing["workDate"] == clean_date
                and existing["startTime"] == clean_start
                and existing["employee"].lower() == clean_employee.lower()
                and existing["kind"] == clean_kind
            ):
                raise ValueError(
                    "Shu sana, kirish, xodim va tur allaqachon bor"
                )

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "boardId": board_id,
            "employee": clean_employee,
            "role": clean_role,
            "kind": clean_kind,
            "workDate": clean_date,
            "startTime": clean_start,
            "endTime": clean_end,
            "status": clean_status,
            "detail": clean_detail,
            "minutes": minutes,
            "hoursLabel": _hours_label(minutes),
            "createdAt": now,
            "updatedAt": now,
        }
        self.entries[eid] = row
        return self._enrich_entry(row)

    def set_entry_status(
        self,
        staff: dict[str, Any],
        entry_id: str,
        status: str,
    ) -> dict[str, Any]:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Yozuv topilmadi")
        board = self.boards.get(entry["boardId"])
        if not board or board["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: reja / ishda / kechikdi / "
                "tugadi / yoq / tasdiqlandi"
            )
        entry["status"] = clean_status
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Yozuv topilmadi")
        board = self.boards.get(entry["boardId"])
        if not board or board["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.entries[entry_id]

    def _kind_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {k: 0 for k in KINDS}
        for entry in entries:
            counts[entry["kind"]] = counts.get(entry["kind"], 0) + 1
        return counts

    def _status_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for entry in entries:
            counts[entry["status"]] = counts.get(entry["status"], 0) + 1
        return counts

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        total_minutes = sum(int(e.get("minutes") or 0) for e in entries)
        return {
            "entriesCount": len(entries),
            "plannedCount": sum(1 for e in entries if e["status"] == "reja"),
            "workingCount": sum(1 for e in entries if e["status"] == "ishda"),
            "lateCount": sum(1 for e in entries if e["status"] == "kechikdi"),
            "doneCount": sum(1 for e in entries if e["status"] == "tugadi"),
            "absentCount": sum(1 for e in entries if e["status"] == "yoq"),
            "approvedCount": sum(
                1 for e in entries if e["status"] == "tasdiqlandi"
            ),
            "totalMinutes": total_minutes,
            "totalHoursLabel": _hours_label(total_minutes),
        }

    def public_board_view(self, code: str) -> dict[str, Any] | None:
        board = self.board_by_code(code)
        if not board:
            return None
        person = self.staff.get(board.get("staffId", ""), {})
        entries = [
            self._enrich_entry(e) for e in self._sorted_entries(board["id"])
        ]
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
                "staffName": person.get("name", ""),
            },
            "entries": entries,
            **self._counts(entries),
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "kindCounts": self._kind_counts(entries),
            "statusCounts": self._status_counts(entries),
        }

    def staff_boards(self, staff: dict[str, Any]) -> dict[str, Any]:
        boards = self.boards_for_staff(staff["id"])
        payload = []
        for board in boards:
            entries = [
                self._enrich_entry(e) for e in self._sorted_entries(board["id"])
            ]
            enriched = self._enrich_board(board)
            payload.append(
                {
                    **enriched,
                    "entries": entries,
                    **self._counts(entries),
                    "kindCounts": self._kind_counts(entries),
                    "statusCounts": self._status_counts(entries),
                }
            )
        return {
            "staff": staff,
            "boards": payload,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
