"""In-memory store for ELON — maktab e'lonlari taxtasi."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


KINDS = [
    "umumiy",
    "darslar",
    "tadbir",
    "sport",
    "otaona",
    "favqulodda",
    "boshqa",
]

KIND_LABELS = {
    "umumiy": "Umumiy",
    "darslar": "Darslar",
    "tadbir": "Tadbir",
    "sport": "Sport",
    "otaona": "Ota-ona",
    "favqulodda": "Favqulodda",
    "boshqa": "Boshqa",
}

LEVELS = [
    "hammaga",
    "oquvchilar",
    "otaona",
    "oqituvchilar",
    "sinf",
    "mamuriyat",
    "boshqa",
]

LEVEL_LABELS = {
    "hammaga": "Hammaga",
    "oquvchilar": "O‘quvchilar",
    "otaona": "Ota-ona",
    "oqituvchilar": "O‘qituvchilar",
    "sinf": "Sinf",
    "mamuriyat": "Ma’muriyat",
    "boshqa": "Boshqa",
}

STATUSES = [
    "qoralama",
    "elon_qilindi",
    "pin",
    "yangilandi",
    "muddati_otgan",
    "bekor",
    "arxiv",
]

STATUS_LABELS = {
    "qoralama": "Qoralama",
    "elon_qilindi": "E’lon qilindi",
    "pin": "Pin",
    "yangilandi": "Yangilandi",
    "muddati_otgan": "Muddati o‘tgan",
    "bekor": "Bekor",
    "arxiv": "Arxiv",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _norm_date(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Muddat YYYY-MM-DD formatida bo‘lsin")
    try:
        datetime.strptime(clean, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError("Muddat YYYY-MM-DD formatida bo‘lsin") from exc
    return clean


def _norm_number(value: str) -> str:
    clean = (value or "").strip()
    if len(clean) < 1:
        raise ValueError("E’lon raqami kerak")
    if len(clean) > 40:
        raise ValueError("E’lon raqami 40 belgidan oshmasin")
    return clean


def _norm_scope(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Kim uchun kerak")
    if len(clean) > 80:
        raise ValueError("Kim uchun 80 belgidan oshmasin")
    return clean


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
            "name": "Nodira Karimova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        board_id = str(uuid.uuid4())
        self.boards[board_id] = {
            "id": board_id,
            "name": "1-son maktab e’lonlari",
            "school": "1-son maktab",
            "code": "7AELON",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "E-01/26",
                "title": "Yangi o‘quv yili ochilishi",
                "kind": "umumiy",
                "level": "hammaga",
                "dueDate": "2026-09-01",
                "status": "pin",
                "scope": "Barcha sinflar",
                "detail": "1-sentabr soat 09:00, maktab hovlisi",
            },
            {
                "number": "E-02/26",
                "title": "Ota-ona yig‘ilishi",
                "kind": "otaona",
                "level": "otaona",
                "dueDate": "2026-08-15",
                "status": "elon_qilindi",
                "scope": "7–9 sinflar",
                "detail": "Akt zal, soat 17:00",
            },
            {
                "number": "E-03/26",
                "title": "Matematika olimpiadasi",
                "kind": "tadbir",
                "level": "oquvchilar",
                "dueDate": "2026-08-20",
                "status": "yangilandi",
                "scope": "7-A, 8-B",
                "detail": "Ro‘yxatdan o‘tish muddati uzaytirildi",
            },
            {
                "number": "E-04/26",
                "title": "Futbol turniri",
                "kind": "sport",
                "level": "oquvchilar",
                "dueDate": "2026-08-12",
                "status": "elon_qilindi",
                "scope": "8–11 sinflar",
                "detail": "Stadion, soat 16:00",
            },
            {
                "number": "E-05/26",
                "title": "Elektr uzilishi",
                "kind": "favqulodda",
                "level": "hammaga",
                "dueDate": "2026-08-06",
                "status": "muddati_otgan",
                "scope": "Butun maktab",
                "detail": "Bugun 14:00–16:00 ta’mirlash",
            },
            {
                "number": "E-06/26",
                "title": "Pedagogik kengash",
                "kind": "darslar",
                "level": "oqituvchilar",
                "dueDate": "2026-08-10",
                "status": "qoralama",
                "scope": "O‘qituvchilar jamoasi",
                "detail": "Qoralama — hali e’lon qilinmagan",
            },
        ]
        for item in samples:
            eid = str(uuid.uuid4())
            now = _now().isoformat()
            self.entries[eid] = {
                "id": eid,
                "boardId": board_id,
                "number": item["number"],
                "title": item["title"],
                "kind": item["kind"],
                "level": item["level"],
                "dueDate": item["dueDate"],
                "status": item["status"],
                "scope": item["scope"],
                "detail": item["detail"],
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
            raise ValueError("Taxta va maktab nomi kerak")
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
        # Pin first, then by due date desc
        status_rank = {
            "pin": 0,
            "elon_qilindi": 1,
            "yangilandi": 2,
            "qoralama": 3,
            "muddati_otgan": 4,
            "bekor": 5,
            "arxiv": 6,
        }
        rows.sort(
            key=lambda e: (
                status_rank.get(e["status"], 9),
                e["dueDate"],
                e["number"].lower(),
            ),
        )
        return rows

    def _enrich_board(self, board: dict[str, Any]) -> dict[str, Any]:
        return {
            **board,
            "statusLabel": "Ochiq" if board["status"] == "ochiq" else board["status"],
        }

    def _enrich_entry(self, entry: dict[str, Any]) -> dict[str, Any]:
        kind = entry.get("kind") or "boshqa"
        level = entry.get("level") or "hammaga"
        status = entry.get("status") or "qoralama"
        return {
            **entry,
            "kindLabel": KIND_LABELS.get(kind, kind),
            "levelLabel": LEVEL_LABELS.get(level, level),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isDraft": status == "qoralama",
            "isPublished": status == "elon_qilindi",
            "isPinned": status == "pin",
            "isUpdated": status == "yangilandi",
            "isExpired": status == "muddati_otgan",
            "isCancelled": status == "bekor",
            "isArchived": status == "arxiv",
            "isActive": status
            in (
                "elon_qilindi",
                "pin",
                "yangilandi",
            ),
        }

    def add_entry(
        self,
        staff: dict[str, Any],
        board_id: str,
        number: str,
        title: str,
        kind: str = "umumiy",
        level: str = "hammaga",
        due_date: str = "",
        status: str = "qoralama",
        scope: str = "",
        detail: str = "",
    ) -> dict[str, Any]:
        board = self.boards.get(board_id)
        if not board or board["staffId"] != staff["id"]:
            raise ValueError("Taxta topilmadi yoki ruxsat yo‘q")

        clean_number = _norm_number(number)
        clean_title = title.strip()
        clean_kind = kind.strip().lower()
        clean_level = level.strip().lower()
        clean_status = status.strip().lower()
        clean_scope = _norm_scope(scope)
        clean_detail = (detail or "").strip()

        if len(clean_title) < 2:
            raise ValueError("E’lon nomi juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("E’lon nomi 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: umumiy / darslar / tadbir / sport / "
                "otaona / favqulodda / boshqa"
            )
        if clean_level not in LEVELS:
            raise ValueError(
                "Auditoriya: hammaga / oquvchilar / otaona / "
                "oqituvchilar / sinf / mamuriyat / boshqa"
            )
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: qoralama / elon_qilindi / pin / "
                "yangilandi / muddati_otgan / bekor / arxiv"
            )
        if len(clean_detail) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")

        clean_due = _norm_date(due_date)

        for existing in self.entries.values():
            if (
                existing["boardId"] == board_id
                and existing["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu e’lon raqami allaqachon bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "boardId": board_id,
            "number": clean_number,
            "title": clean_title,
            "kind": clean_kind,
            "level": clean_level,
            "dueDate": clean_due,
            "status": clean_status,
            "scope": clean_scope,
            "detail": clean_detail,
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
            raise ValueError("E’lon topilmadi")
        board = self.boards.get(entry["boardId"])
        if not board or board["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: qoralama / elon_qilindi / pin / "
                "yangilandi / muddati_otgan / bekor / arxiv"
            )
        entry["status"] = clean_status
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("E’lon topilmadi")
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
        return {
            "entriesCount": len(entries),
            "draftCount": sum(1 for e in entries if e["status"] == "qoralama"),
            "publishedCount": sum(
                1 for e in entries if e["status"] == "elon_qilindi"
            ),
            "pinnedCount": sum(1 for e in entries if e["status"] == "pin"),
            "updatedCount": sum(
                1 for e in entries if e["status"] == "yangilandi"
            ),
            "expiredCount": sum(
                1 for e in entries if e["status"] == "muddati_otgan"
            ),
            "cancelledCount": sum(1 for e in entries if e["status"] == "bekor"),
            "archivedCount": sum(1 for e in entries if e["status"] == "arxiv"),
        }

    def public_board_view(self, code: str) -> dict[str, Any] | None:
        board = self.board_by_code(code)
        if not board:
            return None
        person = self.staff.get(board.get("staffId", ""), {})
        # Public view hides drafts
        raw = [
            e
            for e in self._sorted_entries(board["id"])
            if e["status"] != "qoralama"
        ]
        entries = [self._enrich_entry(e) for e in raw]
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
            "levels": LEVELS,
            "levelLabels": LEVEL_LABELS,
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
            "levels": LEVELS,
            "levelLabels": LEVEL_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
