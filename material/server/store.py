"""In-memory store for MATERIAL — dars materiallari banki."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


MATERIAL_TYPES = [
    "dars_rejasi",
    "taqdimot",
    "varaqa",
    "test",
    "video",
    "amaliyot",
    "boshqa",
]

MATERIAL_TYPE_LABELS = {
    "dars_rejasi": "Dars rejasi",
    "taqdimot": "Taqdimot",
    "varaqa": "Varaqa",
    "test": "Test",
    "video": "Video",
    "amaliyot": "Amaliyot",
    "boshqa": "Boshqa",
}

STATUSES = [
    "yangi",
    "korildi",
    "tasdiqlangan",
    "nashr",
    "yangilanish",
    "arxiv",
]

STATUS_LABELS = {
    "yangi": "Yangi",
    "korildi": "Ko‘rildi",
    "tasdiqlangan": "Tasdiqlangan",
    "nashr": "Nashr",
    "yangilanish": "Yangilanish",
    "arxiv": "Arxiv",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _norm_number(value: str) -> str:
    clean = (value or "").strip()
    if len(clean) < 1:
        raise ValueError("Material raqami kerak")
    if len(clean) > 40:
        raise ValueError("Material raqami 40 belgidan oshmasin")
    return clean


def _next_entry_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"MT-{seq:02d}/26"


def _parse_pages(value: float | int | str) -> int:
    try:
        count = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("Sahifa: butun son kerak") from exc
    if count < 0 or count > 500:
        raise ValueError("Sahifa: 0–500 oralig‘ida")
    return count


def _norm_grade(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Sinf / daraja kerak")
    if len(clean) > 40:
        raise ValueError("Sinf 40 belgidan oshmasin")
    return clean


class Store:
    def __init__(self) -> None:
        self.staff: dict[str, dict[str, Any]] = {}
        self.banks: dict[str, dict[str, Any]] = {}
        self.entries: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> staff_id
        self._seed()

    def _seed(self) -> None:
        staff_id = str(uuid.uuid4())
        self.staff[staff_id] = {
            "id": staff_id,
            "name": "Dilnoza Karimova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        bank_id = str(uuid.uuid4())
        self.banks[bank_id] = {
            "id": bank_id,
            "name": "1-son maktab material banki",
            "school": "1-son maktab",
            "code": "7AMTRL",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "MT-01/26",
                "title": "Matematika 7 — kvadrat tenglamalar dars rejasi",
                "materialType": "dars_rejasi",
                "subject": "Matematika",
                "grade": "7-sinf",
                "author": "N. Rahimova",
                "pages": 4,
                "status": "nashr",
                "contact": "+998901110011",
                "note": "Maqsad, bosqichlar, baholash rubrikasi va uy vazifasi.",
                "action": "Metodbirlashmada tasdiqlangan va nashr qilingan.",
            },
            {
                "number": "MT-02/26",
                "title": "Ona tili — matn tahlili taqdimoti",
                "materialType": "taqdimot",
                "subject": "Ona tili",
                "grade": "8-B",
                "author": "M. Yusupova",
                "pages": 12,
                "status": "tasdiqlangan",
                "contact": "+998907770022",
                "note": "Slaydlar: tahlil savollari, misollar, mustaqil ish.",
                "action": "Direktor o‘rinbosari tasdiqladi.",
            },
            {
                "number": "MT-03/26",
                "title": "Fizika — mexanika laboratoriya varaqasi",
                "materialType": "varaqa",
                "subject": "Fizika",
                "grade": "9-sinf",
                "author": "A. Karimov",
                "pages": 2,
                "status": "korildi",
                "contact": "+998933330033",
                "note": "Jadval, o‘lchovlar va xulosa qismi.",
                "action": "Ko‘rib chiqildi — biroz tahrir kerak.",
            },
            {
                "number": "MT-04/26",
                "title": "Ingliz tili — listening mini-test",
                "materialType": "test",
                "subject": "Ingliz tili",
                "grade": "6-A",
                "author": "L. Ahmedova",
                "pages": 3,
                "status": "yangi",
                "contact": "+998944440044",
                "note": "10 ta savol, audio havola va javob kaliti.",
                "action": "",
            },
            {
                "number": "MT-05/26",
                "title": "Tarix — mustaqillik mavzusi video darsi",
                "materialType": "video",
                "subject": "Tarix",
                "grade": "10-sinf",
                "author": "S. Ergasheva",
                "pages": 1,
                "status": "yangilanish",
                "contact": "ofis@maktab.uz",
                "note": "15 daqiqalik video + savollar varaqasi.",
                "action": "Yangilangan versiya kutilmoqda.",
            },
            {
                "number": "MT-06/26",
                "title": "Kimyo — eski yil amaliyot to‘plami",
                "materialType": "amaliyot",
                "subject": "Kimyo",
                "grade": "11-sinf",
                "author": "Yangi o‘qituvchi",
                "pages": 8,
                "status": "arxiv",
                "contact": "arxiv@maktab.uz",
                "note": "O‘tgan o‘quv yili amaliyotlari — arxiv.",
                "action": "Yangi yilga ko‘chirilmadi.",
            },
        ]
        for item in samples:
            eid = str(uuid.uuid4())
            now = _now().isoformat()
            self.entries[eid] = {
                "id": eid,
                "bankId": bank_id,
                "number": item["number"],
                "title": item["title"],
                "materialType": item["materialType"],
                "subject": item["subject"],
                "grade": item["grade"],
                "author": item["author"],
                "pages": item["pages"],
                "status": item["status"],
                "contact": item["contact"],
                "note": item["note"],
                "action": item["action"],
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

    def create_bank(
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
            raise ValueError("Bank va maktab nomi kerak")
        bid = str(uuid.uuid4())
        code = _code()
        while self.bank_by_code(code):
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
        self.banks[bid] = row
        return self._enrich_bank(row)

    def banks_for_staff(self, staff_id: str) -> list[dict[str, Any]]:
        return [b for b in self.banks.values() if b["staffId"] == staff_id]

    def bank_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.banks.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_entries(self, bank_id: str) -> list[dict[str, Any]]:
        rows = [r for r in self.entries.values() if r["bankId"] == bank_id]
        status_rank = {
            "yangi": 0,
            "korildi": 1,
            "tasdiqlangan": 2,
            "nashr": 3,
            "yangilanish": 4,
            "arxiv": 5,
        }
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                r["subject"].lower(),
                r["number"].lower(),
            ),
        )
        return rows

    def _enrich_bank(self, bank: dict[str, Any]) -> dict[str, Any]:
        return {
            **bank,
            "statusLabel": "Ochiq" if bank["status"] == "ochiq" else bank["status"],
        }

    def _enrich_entry(
        self,
        entry: dict[str, Any],
        *,
        public: bool = False,
    ) -> dict[str, Any]:
        material_type = entry.get("materialType") or "boshqa"
        status = entry.get("status") or "yangi"
        pages = int(entry.get("pages") or 0)
        base = {
            **entry,
            "materialTypeLabel": MATERIAL_TYPE_LABELS.get(
                material_type, material_type
            ),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isNew": status == "yangi",
            "isReviewed": status == "korildi",
            "isApproved": status == "tasdiqlangan",
            "isPublished": status == "nashr",
            "isUpdating": status == "yangilanish",
            "isArchived": status == "arxiv",
            "isOpen": status
            in ("yangi", "korildi", "tasdiqlangan", "nashr", "yangilanish"),
            "hasPages": pages > 0,
            "hasAction": bool((entry.get("action") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def add_entry_public(
        self,
        code: str,
        title: str,
        material_type: str = "dars_rejasi",
        subject: str = "",
        grade: str = "",
        author: str = "",
        pages: float | int | str = 0,
        contact: str = "",
        note: str = "",
        number: str = "",
    ) -> dict[str, Any]:
        bank = self.bank_by_code(code)
        if not bank:
            raise ValueError("Bank kodi topilmadi")
        if bank["status"] != "ochiq":
            raise ValueError("Bank yopiq")

        existing = self._sorted_entries(bank["id"])
        clean_number = (
            _norm_number(number) if number.strip() else _next_entry_number(existing)
        )
        clean_title = title.strip()
        clean_type = material_type.strip().lower()
        clean_subject = subject.strip()
        clean_grade = _norm_grade(grade)
        clean_author = author.strip()
        clean_pages = _parse_pages(pages)
        clean_contact = contact.strip()
        clean_note = note.strip()

        if len(clean_title) < 3:
            raise ValueError("Material nomi kerak")
        if len(clean_title) > 120:
            raise ValueError("Material nomi 120 belgidan oshmasin")
        if clean_type not in MATERIAL_TYPES:
            raise ValueError(
                "Tur: dars_rejasi / taqdimot / varaqa / test / "
                "video / amaliyot / boshqa"
            )
        if len(clean_subject) < 2:
            raise ValueError("Fan kerak")
        if len(clean_subject) > 60:
            raise ValueError("Fan 60 belgidan oshmasin")
        if len(clean_author) < 2:
            raise ValueError("Muallif kerak")
        if len(clean_author) > 80:
            raise ValueError("Muallif 80 belgidan oshmasin")
        if len(clean_contact) < 5:
            raise ValueError("Aloqa (telefon yoki email) kerak")
        if len(clean_contact) > 80:
            raise ValueError("Aloqa 80 belgidan oshmasin")
        if len(clean_note) < 3:
            raise ValueError("Tavsif kamida 3 belgi")
        if len(clean_note) > 800:
            raise ValueError("Tavsif 800 belgidan oshmasin")

        for existing_row in self.entries.values():
            if (
                existing_row["bankId"] == bank["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu material raqami allaqachon bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "bankId": bank["id"],
            "number": clean_number,
            "title": clean_title,
            "materialType": clean_type,
            "subject": clean_subject,
            "grade": clean_grade,
            "author": clean_author,
            "pages": clean_pages,
            "status": "yangi",
            "contact": clean_contact,
            "note": clean_note,
            "action": "",
            "createdAt": now,
            "updatedAt": now,
        }
        self.entries[eid] = row
        return self._enrich_entry(row, public=True)

    def add_entry_staff(
        self,
        staff: dict[str, Any],
        bank_id: str,
        title: str,
        material_type: str = "dars_rejasi",
        subject: str = "",
        grade: str = "",
        author: str = "",
        pages: float | int | str = 0,
        contact: str = "",
        note: str = "",
        number: str = "",
        status: str = "yangi",
    ) -> dict[str, Any]:
        bank = self.banks.get(bank_id)
        if not bank or bank["staffId"] != staff["id"]:
            raise ValueError("Bank topilmadi yoki ruxsat yo‘q")

        result = self.add_entry_public(
            bank["code"],
            title,
            material_type,
            subject,
            grade,
            author,
            pages,
            contact,
            note,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / korildi / tasdiqlangan / nashr / yangilanish / arxiv"
            )
        entry = self.entries[result["id"]]
        entry["status"] = clean_status
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def set_entry_status(
        self,
        staff: dict[str, Any],
        entry_id: str,
        status: str,
        action: str | None = None,
        pages: float | int | str | None = None,
    ) -> dict[str, Any]:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Material topilmadi")
        bank = self.banks.get(entry["bankId"])
        if not bank or bank["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / korildi / tasdiqlangan / nashr / yangilanish / arxiv"
            )
        entry["status"] = clean_status
        if action is not None:
            clean_action = action.strip()
            if len(clean_action) > 600:
                raise ValueError("Izoh matni 600 belgidan oshmasin")
            entry["action"] = clean_action
        if pages is not None:
            entry["pages"] = _parse_pages(pages)
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Material topilmadi")
        bank = self.banks.get(entry["bankId"])
        if not bank or bank["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.entries[entry_id]

    def _type_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in MATERIAL_TYPES}
        for entry in entries:
            counts[entry["materialType"]] = counts.get(entry["materialType"], 0) + 1
        return counts

    def _status_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for entry in entries:
            counts[entry["status"]] = counts.get(entry["status"], 0) + 1
        return counts

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, Any]:
        pages_total = sum(int(r.get("pages") or 0) for r in entries)
        return {
            "materialsCount": len(entries),
            "newCount": sum(1 for r in entries if r["status"] == "yangi"),
            "reviewedCount": sum(1 for r in entries if r["status"] == "korildi"),
            "approvedCount": sum(1 for r in entries if r["status"] == "tasdiqlangan"),
            "publishedCount": sum(1 for r in entries if r["status"] == "nashr"),
            "updatingCount": sum(1 for r in entries if r["status"] == "yangilanish"),
            "archivedCount": sum(1 for r in entries if r["status"] == "arxiv"),
            "pagesTotal": pages_total,
        }

    def public_bank_view(self, code: str) -> dict[str, Any] | None:
        bank = self.bank_by_code(code)
        if not bank:
            return None
        person = self.staff.get(bank.get("staffId", ""), {})
        raw = [
            r
            for r in self._sorted_entries(bank["id"])
            if r["status"] != "arxiv"
        ]
        entries = [self._enrich_entry(r, public=True) for r in raw]
        enriched = self._enrich_bank(bank)
        return {
            "bank": {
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
            "materialTypes": MATERIAL_TYPES,
            "materialTypeLabels": MATERIAL_TYPE_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "typeCounts": self._type_counts(entries),
            "statusCounts": self._status_counts(entries),
        }

    def staff_banks(self, staff: dict[str, Any]) -> dict[str, Any]:
        banks = self.banks_for_staff(staff["id"])
        payload = []
        for bank in banks:
            entries = [
                self._enrich_entry(r) for r in self._sorted_entries(bank["id"])
            ]
            enriched = self._enrich_bank(bank)
            payload.append(
                {
                    **enriched,
                    "entries": entries,
                    **self._counts(entries),
                    "typeCounts": self._type_counts(entries),
                    "statusCounts": self._status_counts(entries),
                }
            )
        return {
            "staff": staff,
            "banks": payload,
            "materialTypes": MATERIAL_TYPES,
            "materialTypeLabels": MATERIAL_TYPE_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
