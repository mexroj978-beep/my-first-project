"""In-memory store for TATIL — maktab ta’til arizalari."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


KINDS = [
    "mehnat",
    "kasallik",
    "oquv",
    "oilaviy",
    "ijtimoiy",
    "boshqa",
]

KIND_LABELS = {
    "mehnat": "Mehnat ta’tili",
    "kasallik": "Kasallik",
    "oquv": "O‘quv ta’tili",
    "oilaviy": "Oilaviy",
    "ijtimoiy": "Ijtimoiy",
    "boshqa": "Boshqa",
}

STATUSES = [
    "ariza",
    "korib",
    "tasdiqlandi",
    "rad",
    "bekor",
    "tugadi",
]

STATUS_LABELS = {
    "ariza": "Ariza",
    "korib": "Ko‘rib chiqilmoqda",
    "tasdiqlandi": "Tasdiqlandi",
    "rad": "Rad etildi",
    "bekor": "Bekor",
    "tugadi": "Tugadi",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _norm_date(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Sana YYYY-MM-DD formatida bo‘lsin")
    try:
        datetime.strptime(clean, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError("Sana YYYY-MM-DD formatida bo‘lsin") from exc
    return clean


def _days_between(start: str, end: str) -> int:
    start_d = datetime.strptime(start, "%Y-%m-%d").date()
    end_d = datetime.strptime(end, "%Y-%m-%d").date()
    if end_d < start_d:
        raise ValueError("Tugash sanasi boshlanishdan oldin bo‘lmasin")
    return (end_d - start_d).days + 1


def _days_label(days: int) -> str:
    if days == 1:
        return "1 kun"
    return f"{days} kun"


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
            "name": "1-son maktab ta’tili",
            "school": "1-son maktab",
            "code": "7ATATL",
            "term": "2025–2026 · yoz",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "person": "N. Yusupova",
                "role": "Sinf rahbari",
                "kind": "mehnat",
                "startDate": "2026-07-10",
                "endDate": "2026-07-24",
                "status": "tugadi",
                "detail": "Yozgi mehnat ta’tili · 15 kun",
            },
            {
                "person": "A. Rahimov",
                "role": "Zavuch",
                "kind": "oilaviy",
                "startDate": "2026-08-08",
                "endDate": "2026-08-12",
                "status": "tasdiqlandi",
                "detail": "Oilaviy tadbir · Toshkent",
            },
            {
                "person": "D. Ismoilov",
                "role": "Xo‘jalik",
                "kind": "kasallik",
                "startDate": "2026-08-01",
                "endDate": "2026-08-05",
                "status": "korib",
                "detail": "Shifokor varaqasi kutilmoqda",
            },
            {
                "person": "M. Karimova",
                "role": "Ingliz tili",
                "kind": "oquv",
                "startDate": "2026-08-15",
                "endDate": "2026-08-25",
                "status": "ariza",
                "detail": "Malaka oshirish kursi · CEFR",
            },
            {
                "person": "B. Toshmatov",
                "role": "Direktor",
                "kind": "ijtimoiy",
                "startDate": "2026-06-20",
                "endDate": "2026-06-22",
                "status": "tasdiqlandi",
                "detail": "Viloyat anjumani",
            },
            {
                "person": "S. Norqulov",
                "role": "Jismoniy tarbiya",
                "kind": "mehnat",
                "startDate": "2026-08-20",
                "endDate": "2026-09-05",
                "status": "rad",
                "detail": "Sport lageri bilan mos kelmaydi",
            },
            {
                "person": "L. Xolmatova",
                "role": "Kutubxonachi",
                "kind": "boshqa",
                "startDate": "2026-08-03",
                "endDate": "2026-08-03",
                "status": "bekor",
                "detail": "Shaxsiy ish — bekor qilindi",
            },
            {
                "person": "A. Saidov",
                "role": "Informatika",
                "kind": "mehnat",
                "startDate": "2026-08-28",
                "endDate": "2026-09-10",
                "status": "ariza",
                "detail": "Kuzgi ta’til · 14 kun",
            },
        ]
        for sample in samples:
            eid = str(uuid.uuid4())
            now = _now().isoformat()
            days = _days_between(sample["startDate"], sample["endDate"])
            self.entries[eid] = {
                "id": eid,
                "boardId": board_id,
                **sample,
                "days": days,
                "daysLabel": _days_label(days),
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
            raise ValueError("Ta’til ro‘yxati va maktab nomi kerak")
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
                e["startDate"],
                e["person"].lower(),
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
        kind = entry.get("kind") or "mehnat"
        status = entry.get("status") or "ariza"
        return {
            **entry,
            "kindLabel": KIND_LABELS.get(kind, kind),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isPending": status == "ariza",
            "isReview": status == "korib",
            "isApproved": status == "tasdiqlandi",
            "isRejected": status == "rad",
            "isCancelled": status == "bekor",
            "isDone": status == "tugadi",
            "isActive": status in ("ariza", "korib", "tasdiqlandi"),
        }

    def add_entry(
        self,
        staff: dict[str, Any],
        board_id: str,
        person: str,
        role: str = "",
        kind: str = "mehnat",
        start_date: str = "",
        end_date: str = "",
        status: str = "ariza",
        detail: str = "",
    ) -> dict[str, Any]:
        board = self.boards.get(board_id)
        if not board or board["staffId"] != staff["id"]:
            raise ValueError("Ta’til ro‘yxati topilmadi yoki ruxsat yo‘q")

        clean_person = person.strip()
        clean_role = (role or "").strip()
        clean_kind = kind.strip().lower()
        clean_status = status.strip().lower()
        clean_detail = (detail or "").strip()

        if len(clean_person) < 2:
            raise ValueError("Xodim ismi juda qisqa")
        if len(clean_person) > 120:
            raise ValueError("Xodim 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: mehnat / kasallik / oquv / "
                "oilaviy / ijtimoiy / boshqa"
            )
        if clean_role and len(clean_role) > 80:
            raise ValueError("Lavozim 80 belgidan oshmasin")
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: ariza / korib / tasdiqlandi / "
                "rad / bekor / tugadi"
            )
        if len(clean_detail) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")

        clean_start = _norm_date(start_date)
        clean_end = _norm_date(end_date)
        days = _days_between(clean_start, clean_end)

        for existing in self.entries.values():
            if (
                existing["boardId"] == board_id
                and existing["startDate"] == clean_start
                and existing["endDate"] == clean_end
                and existing["person"].lower() == clean_person.lower()
                and existing["kind"] == clean_kind
            ):
                raise ValueError(
                    "Shu sana, xodim va tur allaqachon bor"
                )

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "boardId": board_id,
            "person": clean_person,
            "role": clean_role,
            "kind": clean_kind,
            "startDate": clean_start,
            "endDate": clean_end,
            "status": clean_status,
            "detail": clean_detail,
            "days": days,
            "daysLabel": _days_label(days),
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
            raise ValueError("Ariza topilmadi")
        board = self.boards.get(entry["boardId"])
        if not board or board["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: ariza / korib / tasdiqlandi / "
                "rad / bekor / tugadi"
            )
        entry["status"] = clean_status
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Ariza topilmadi")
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

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, int | str]:
        total_days = sum(int(e.get("days") or 0) for e in entries)
        return {
            "entriesCount": len(entries),
            "pendingCount": sum(1 for e in entries if e["status"] == "ariza"),
            "reviewCount": sum(1 for e in entries if e["status"] == "korib"),
            "approvedCount": sum(
                1 for e in entries if e["status"] == "tasdiqlandi"
            ),
            "rejectedCount": sum(1 for e in entries if e["status"] == "rad"),
            "cancelledCount": sum(1 for e in entries if e["status"] == "bekor"),
            "doneCount": sum(1 for e in entries if e["status"] == "tugadi"),
            "totalDays": total_days,
            "totalDaysLabel": _days_label(total_days),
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
