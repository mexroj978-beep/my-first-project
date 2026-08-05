"""In-memory store for SHARTNOMA — maktab shartnomalari."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


KINDS = [
    "mehnat",
    "otaona",
    "oquv",
    "ijara",
    "xizmat",
    "hamkorlik",
    "boshqa",
]

KIND_LABELS = {
    "mehnat": "Mehnat",
    "otaona": "Ota-ona",
    "oquv": "O‘quv",
    "ijara": "Ijara",
    "xizmat": "Xizmat",
    "hamkorlik": "Hamkorlik",
    "boshqa": "Boshqa",
}

STATUSES = [
    "loyiha",
    "kelishuv",
    "imzolandi",
    "amalda",
    "tugagan",
    "bekor",
]

STATUS_LABELS = {
    "loyiha": "Loyiha",
    "kelishuv": "Kelishuvda",
    "imzolandi": "Imzolandi",
    "amalda": "Amalda",
    "tugagan": "Tugagan",
    "bekor": "Bekor",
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


def _norm_number(value: str) -> str:
    clean = (value or "").strip()
    if len(clean) < 1:
        raise ValueError("Shartnoma raqami kerak")
    if len(clean) > 40:
        raise ValueError("Shartnoma raqami 40 belgidan oshmasin")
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
            "name": "Zarina Qodirova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        board_id = str(uuid.uuid4())
        self.boards[board_id] = {
            "id": board_id,
            "name": "1-son maktab shartnomalari",
            "school": "1-son maktab",
            "code": "7ASHRT",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "M-01/26",
                "party": "N. Yusupova",
                "role": "Sinf rahbari",
                "kind": "mehnat",
                "signedDate": "2026-08-01",
                "endDate": "2027-08-01",
                "status": "amalda",
                "amount": "4 200 000 so‘m/oy",
                "detail": "1,0 stavka · 5–«A»",
            },
            {
                "number": "O-14/26",
                "party": "A. Rahimov (ota)",
                "role": "7–«B» o‘quvchi ota-onasi",
                "kind": "otaona",
                "signedDate": "2026-08-03",
                "endDate": "2027-05-25",
                "status": "imzolandi",
                "amount": "—",
                "detail": "Ovqatlanish va ekskursiya roziligi",
            },
            {
                "number": "Q-03/26",
                "party": "D. Ismoilov",
                "role": "10–«A» o‘quvchi",
                "kind": "oquv",
                "signedDate": "2026-08-04",
                "endDate": "2027-05-25",
                "status": "loyiha",
                "amount": "—",
                "detail": "Qo‘shimcha informatika kursi",
            },
            {
                "number": "I-02/26",
                "party": "«Yashil Bog‘» MChJ",
                "role": "Ijara oluvchi",
                "kind": "ijara",
                "signedDate": "2026-07-20",
                "endDate": "2026-12-31",
                "status": "amalda",
                "amount": "3 500 000 so‘m/oy",
                "detail": "Sport zali · dam olish kunlari",
            },
            {
                "number": "X-08/26",
                "party": "«Toza Maktab» MChJ",
                "role": "Xizmat ko‘rsatuvchi",
                "kind": "xizmat",
                "signedDate": "2026-07-15",
                "endDate": "2027-07-15",
                "status": "kelishuv",
                "amount": "12 000 000 so‘m/oy",
                "detail": "Kunlik tozalash va dezinfeksiya",
            },
            {
                "number": "H-01/26",
                "party": "IT Park filiali",
                "role": "Hamkor",
                "kind": "hamkorlik",
                "signedDate": "2026-08-05",
                "endDate": "2027-08-05",
                "status": "imzolandi",
                "amount": "—",
                "detail": "Robototexnika klubiga mentorlik",
            },
            {
                "number": "B-05/25",
                "party": "L. Xolmatova",
                "role": "Kutubxonachi",
                "kind": "boshqa",
                "signedDate": "2025-09-01",
                "endDate": "2026-06-10",
                "status": "tugagan",
                "amount": "—",
                "detail": "Vaqtincha o‘rinbosarlik",
            },
            {
                "number": "M-02/26",
                "party": "A. Saidov",
                "role": "Kimyo o‘qituvchisi",
                "kind": "mehnat",
                "signedDate": "2026-08-06",
                "endDate": "2027-08-06",
                "status": "bekor",
                "amount": "3 150 000 so‘m/oy",
                "detail": "0,75 stavka — ariza qaytarildi",
            },
        ]
        for sample in samples:
            eid = str(uuid.uuid4())
            now = _now().isoformat()
            self.entries[eid] = {
                "id": eid,
                "boardId": board_id,
                **sample,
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
            raise ValueError("Jurnal va maktab nomi kerak")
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
                e["signedDate"],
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
        status = entry.get("status") or "loyiha"
        return {
            **entry,
            "kindLabel": KIND_LABELS.get(kind, kind),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isDraft": status == "loyiha",
            "isNegotiating": status == "kelishuv",
            "isSigned": status == "imzolandi",
            "isActive": status == "amalda",
            "isEnded": status == "tugagan",
            "isCancelled": status == "bekor",
            "isOpen": status in ("loyiha", "kelishuv", "imzolandi", "amalda"),
        }

    def add_entry(
        self,
        staff: dict[str, Any],
        board_id: str,
        number: str,
        party: str,
        role: str = "",
        kind: str = "mehnat",
        signed_date: str = "",
        end_date: str = "",
        status: str = "loyiha",
        amount: str = "",
        detail: str = "",
    ) -> dict[str, Any]:
        board = self.boards.get(board_id)
        if not board or board["staffId"] != staff["id"]:
            raise ValueError("Jurnal topilmadi yoki ruxsat yo‘q")

        clean_number = _norm_number(number)
        clean_party = party.strip()
        clean_role = (role or "").strip()
        clean_kind = kind.strip().lower()
        clean_status = status.strip().lower()
        clean_amount = (amount or "").strip()
        clean_detail = (detail or "").strip()

        if len(clean_party) < 2:
            raise ValueError("Tomoni ismi juda qisqa")
        if len(clean_party) > 120:
            raise ValueError("Tomoni 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: mehnat / otaona / oquv / "
                "ijara / xizmat / hamkorlik / boshqa"
            )
        if clean_role and len(clean_role) > 80:
            raise ValueError("Lavozim / rol 80 belgidan oshmasin")
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: loyiha / kelishuv / imzolandi / amalda / tugagan / bekor"
            )
        if len(clean_amount) > 80:
            raise ValueError("Summa 80 belgidan oshmasin")
        if len(clean_detail) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")

        clean_signed = _norm_date(signed_date)
        clean_end = ""
        if (end_date or "").strip():
            clean_end = _norm_date(end_date)
            if clean_end < clean_signed:
                raise ValueError("Tugash sanasi imzo sanasidan oldin bo‘lmasin")

        for existing in self.entries.values():
            if (
                existing["boardId"] == board_id
                and existing["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu shartnoma raqami allaqachon bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "boardId": board_id,
            "number": clean_number,
            "party": clean_party,
            "role": clean_role,
            "kind": clean_kind,
            "signedDate": clean_signed,
            "endDate": clean_end,
            "status": clean_status,
            "amount": clean_amount,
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
            raise ValueError("Shartnoma topilmadi")
        board = self.boards.get(entry["boardId"])
        if not board or board["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: loyiha / kelishuv / imzolandi / amalda / tugagan / bekor"
            )
        entry["status"] = clean_status
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Shartnoma topilmadi")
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
            "draftCount": sum(1 for e in entries if e["status"] == "loyiha"),
            "negotiatingCount": sum(1 for e in entries if e["status"] == "kelishuv"),
            "signedCount": sum(1 for e in entries if e["status"] == "imzolandi"),
            "activeCount": sum(1 for e in entries if e["status"] == "amalda"),
            "endedCount": sum(1 for e in entries if e["status"] == "tugagan"),
            "cancelledCount": sum(1 for e in entries if e["status"] == "bekor"),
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
