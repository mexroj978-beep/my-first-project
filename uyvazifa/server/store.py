"""In-memory store for UYVAZIFA — uy vazifalari daftari."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


KINDS = [
    "yozma",
    "ogzaki",
    "test",
    "loyiha",
    "ijodiy",
    "amaliy",
    "boshqa",
]

KIND_LABELS = {
    "yozma": "Yozma",
    "ogzaki": "Og‘zaki",
    "test": "Test",
    "loyiha": "Loyiha",
    "ijodiy": "Ijodiy",
    "amaliy": "Amaliy",
    "boshqa": "Boshqa",
}

LEVELS = [
    "matematika",
    "ona_tili",
    "adabiyot",
    "ingliz",
    "fizika",
    "informatika",
    "boshqa",
]

LEVEL_LABELS = {
    "matematika": "Matematika",
    "ona_tili": "Ona tili",
    "adabiyot": "Adabiyot",
    "ingliz": "Ingliz tili",
    "fizika": "Fizika",
    "informatika": "Informatika",
    "boshqa": "Boshqa fan",
}

STATUSES = [
    "berildi",
    "bajarilmoqda",
    "topshirildi",
    "tekshiruvda",
    "baholandi",
    "kechikdi",
    "arxiv",
]

STATUS_LABELS = {
    "berildi": "Berildi",
    "bajarilmoqda": "Bajarilmoqda",
    "topshirildi": "Topshirildi",
    "tekshiruvda": "Tekshiruvda",
    "baholandi": "Baholandi",
    "kechikdi": "Kechikdi",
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
        raise ValueError("Vazifa raqami kerak")
    if len(clean) > 40:
        raise ValueError("Vazifa raqami 40 belgidan oshmasin")
    return clean


def _norm_scope(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Sinf / o‘quvchi kerak")
    if len(clean) > 80:
        raise ValueError("Sinf / o‘quvchi 80 belgidan oshmasin")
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
            "name": "Sevara Normatova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        board_id = str(uuid.uuid4())
        self.boards[board_id] = {
            "id": board_id,
            "name": "7-A uy vazifalari",
            "school": "1-son maktab",
            "code": "7AUYVZ",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "U-01/26",
                "title": "Kvadrat tenglamalar",
                "kind": "yozma",
                "level": "matematika",
                "dueDate": "2026-08-07",
                "status": "berildi",
                "scope": "7-A sinf",
                "detail": "§12, 1–10 misollar",
            },
            {
                "number": "U-02/26",
                "title": "Insho: Bahor",
                "kind": "ijodiy",
                "level": "adabiyot",
                "dueDate": "2026-08-08",
                "status": "bajarilmoqda",
                "scope": "7-A sinf",
                "detail": "Kamida 1 bet",
            },
            {
                "number": "U-03/26",
                "title": "Present Perfect testi",
                "kind": "test",
                "level": "ingliz",
                "dueDate": "2026-08-06",
                "status": "topshirildi",
                "scope": "Aliyev Sardor · 7-A",
                "detail": "Online test 20 savol",
            },
            {
                "number": "U-04/26",
                "title": "Python sikllar",
                "kind": "amaliy",
                "level": "informatika",
                "dueDate": "2026-08-05",
                "status": "tekshiruvda",
                "scope": "Karimova Dilnoza · 7-A",
                "detail": "for/while bo‘yicha 3 dastur",
            },
            {
                "number": "U-05/26",
                "title": "Nyuton qonunlari",
                "kind": "ogzaki",
                "level": "fizika",
                "dueDate": "2026-08-04",
                "status": "baholandi",
                "scope": "7-A sinf",
                "detail": "Og‘zaki so‘rov — 5 ball",
            },
            {
                "number": "U-06/26",
                "title": "Diktant tayyorlash",
                "kind": "yozma",
                "level": "ona_tili",
                "dueDate": "2026-08-03",
                "status": "kechikdi",
                "scope": "Toshmatov Javohir · 7-A",
                "detail": "Muddat o‘tdi",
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
            raise ValueError("Daftar va maktab nomi kerak")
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
                e["dueDate"],
                e["number"].lower(),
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
        kind = entry.get("kind") or "boshqa"
        level = entry.get("level") or "boshqa"
        status = entry.get("status") or "berildi"
        return {
            **entry,
            "kindLabel": KIND_LABELS.get(kind, kind),
            "levelLabel": LEVEL_LABELS.get(level, level),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isAssigned": status == "berildi",
            "isInProgress": status == "bajarilmoqda",
            "isSubmitted": status == "topshirildi",
            "isReviewing": status == "tekshiruvda",
            "isGraded": status == "baholandi",
            "isLate": status == "kechikdi",
            "isArchived": status == "arxiv",
            "isActive": status
            in (
                "berildi",
                "bajarilmoqda",
                "topshirildi",
                "tekshiruvda",
                "kechikdi",
            ),
        }

    def add_entry(
        self,
        staff: dict[str, Any],
        board_id: str,
        number: str,
        title: str,
        kind: str = "yozma",
        level: str = "matematika",
        due_date: str = "",
        status: str = "berildi",
        scope: str = "",
        detail: str = "",
    ) -> dict[str, Any]:
        board = self.boards.get(board_id)
        if not board or board["staffId"] != staff["id"]:
            raise ValueError("Daftar topilmadi yoki ruxsat yo‘q")

        clean_number = _norm_number(number)
        clean_title = title.strip()
        clean_kind = kind.strip().lower()
        clean_level = level.strip().lower()
        clean_status = status.strip().lower()
        clean_scope = _norm_scope(scope)
        clean_detail = (detail or "").strip()

        if len(clean_title) < 2:
            raise ValueError("Vazifa nomi juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Vazifa nomi 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: yozma / ogzaki / test / loyiha / "
                "ijodiy / amaliy / boshqa"
            )
        if clean_level not in LEVELS:
            raise ValueError(
                "Fan: matematika / ona_tili / adabiyot / ingliz / "
                "fizika / informatika / boshqa"
            )
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: berildi / bajarilmoqda / topshirildi / "
                "tekshiruvda / baholandi / kechikdi / arxiv"
            )
        if len(clean_detail) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")

        clean_due = _norm_date(due_date)

        for existing in self.entries.values():
            if (
                existing["boardId"] == board_id
                and existing["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu vazifa raqami allaqachon bor")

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
            raise ValueError("Uy vazifasi topilmadi")
        board = self.boards.get(entry["boardId"])
        if not board or board["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: berildi / bajarilmoqda / topshirildi / "
                "tekshiruvda / baholandi / kechikdi / arxiv"
            )
        entry["status"] = clean_status
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Uy vazifasi topilmadi")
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
            "assignedCount": sum(1 for e in entries if e["status"] == "berildi"),
            "inProgressCount": sum(
                1 for e in entries if e["status"] == "bajarilmoqda"
            ),
            "submittedCount": sum(
                1 for e in entries if e["status"] == "topshirildi"
            ),
            "reviewingCount": sum(
                1 for e in entries if e["status"] == "tekshiruvda"
            ),
            "gradedCount": sum(1 for e in entries if e["status"] == "baholandi"),
            "lateCount": sum(1 for e in entries if e["status"] == "kechikdi"),
            "archivedCount": sum(1 for e in entries if e["status"] == "arxiv"),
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
