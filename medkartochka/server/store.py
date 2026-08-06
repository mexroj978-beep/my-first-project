"""In-memory store for MEDKARTOCHKA — o‘quvchi tibbiy kartochkalari."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


CARD_TYPES = [
    "asosiy",
    "chronik",
    "allergiya",
    "emlash",
    "cheklov",
    "boshqa",
]

CARD_TYPE_LABELS = {
    "asosiy": "Asosiy karta",
    "chronik": "Surunkali kasallik",
    "allergiya": "Allergiya",
    "emlash": "Emlash",
    "cheklov": "Jismoniy cheklov",
    "boshqa": "Boshqa",
}

PRIORITIES = ["past", "oddiy", "yuqori"]

PRIORITY_LABELS = {
    "past": "Past",
    "oddiy": "Oddiy",
    "yuqori": "Yuqori",
}

STATUSES = [
    "yangi",
    "tekshiruvda",
    "tasdiqlangan",
    "kuzatuvda",
    "yopilgan",
    "arxiv",
]

STATUS_LABELS = {
    "yangi": "Yangi",
    "tekshiruvda": "Tekshiruvda",
    "tasdiqlangan": "Tasdiqlangan",
    "kuzatuvda": "Kuzatuvda",
    "yopilgan": "Yopilgan",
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
        raise ValueError("Yozuv raqami kerak")
    if len(clean) > 40:
        raise ValueError("Yozuv raqami 40 belgidan oshmasin")
    return clean


def _next_entry_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"MK-{seq:02d}/26"


def _norm_date(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Sana kerak")
    if len(clean) > 40:
        raise ValueError("Sana 40 belgidan oshmasin")
    return clean


def _norm_student(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("O‘quvchi kerak")
    if len(clean) > 80:
        raise ValueError("O‘quvchi 80 belgidan oshmasin")
    return clean


def _norm_class(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Sinf kerak")
    if len(clean) > 40:
        raise ValueError("Sinf 40 belgidan oshmasin")
    return clean


def _norm_diagnosis(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Tashxis / holat kerak")
    if len(clean) > 120:
        raise ValueError("Tashxis 120 belgidan oshmasin")
    return clean


def _norm_doctor(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Shifokor / tibbiy xodim kerak")
    if len(clean) > 80:
        raise ValueError("Shifokor 80 belgidan oshmasin")
    return clean


class Store:
    def __init__(self) -> None:
        self.staff: dict[str, dict[str, Any]] = {}
        self.panels: dict[str, dict[str, Any]] = {}
        self.entries: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> staff_id
        self._seed()

    def _seed(self) -> None:
        staff_id = str(uuid.uuid4())
        self.staff[staff_id] = {
            "id": staff_id,
            "name": "Nodira Rahimova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        panel_id = str(uuid.uuid4())
        self.panels[panel_id] = {
            "id": panel_id,
            "name": "1-son maktab tibbiy kartoteka",
            "school": "1-son maktab",
            "code": "7AMEDK",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "MK-01/26",
                "title": "Asosiy tibbiy karta",
                "cardType": "asosiy",
                "cardDate": "2026-01-15",
                "studentName": "Aziz Karimov",
                "className": "6-B",
                "diagnosis": "Sog‘lom; yillik ko‘rik o‘tgan",
                "doctorName": "Dr. Malika Tosheva",
                "priority": "oddiy",
                "status": "tasdiqlangan",
                "contact": "+998901110011",
                "note": "Qon guruhi A(II)+; ko‘rish 1.0/1.0.",
                "action": "Karta papkaga qo‘yildi.",
            },
            {
                "number": "MK-02/26",
                "title": "Bronxial astma kuzatuvi",
                "cardType": "chronik",
                "cardDate": "2026-02-20",
                "studentName": "Madina Aliyeva",
                "className": "8-A",
                "diagnosis": "Bronxial astma, engil kechish",
                "doctorName": "Dr. Sardor Yusupov",
                "priority": "yuqori",
                "status": "kuzatuvda",
                "contact": "ona@aliyeva.uz",
                "note": "Ingalator doimo sumkada; jismoniy tarbiyada yengil yuklama.",
                "action": "Oyiga bir marta nazorat.",
            },
            {
                "number": "MK-03/26",
                "title": "Yong‘oq allergiyasi",
                "cardType": "allergiya",
                "cardDate": "2026-03-08",
                "studentName": "Jasur Tursunov",
                "className": "5-V",
                "diagnosis": "Yong‘oq va araxis allergiyasi",
                "doctorName": "Dr. Dilnoza Karimova",
                "priority": "yuqori",
                "status": "yangi",
                "contact": "+998933330033",
                "note": "Oshxona menyusidan chiqarish; epi-pen maktabda saqlanadi.",
                "action": "",
            },
            {
                "number": "MK-04/26",
                "title": "DTP emlash yakuni",
                "cardType": "emlash",
                "cardDate": "2026-03-22",
                "studentName": "Sevinch Yusupova",
                "className": "9-A",
                "diagnosis": "DTP revaksinatsiya",
                "doctorName": "Hamshira Nodira Rahimova",
                "priority": "oddiy",
                "status": "tekshiruvda",
                "contact": "+998944440044",
                "note": "Emlashdan keyin 30 daqiqa kuzatuv; isitma bo‘lmagan.",
                "action": "Sertifikat kutilmoqda.",
            },
            {
                "number": "MK-05/26",
                "title": "Sport cheklovi: umurtqa",
                "cardType": "cheklov",
                "cardDate": "2025-12-10",
                "studentName": "Sardor Rahimov",
                "className": "7-A",
                "diagnosis": "Skolioz II daraja",
                "doctorName": "Dr. Olim Bekmurodov",
                "priority": "yuqori",
                "status": "yopilgan",
                "contact": "ota@rahimov.uz",
                "note": "Og‘ir yuklama va sakrash mashqlari taqiqlangan.",
                "action": "Jismoniy tarbiya o‘qituvchisiga xabar berildi.",
            },
            {
                "number": "MK-06/26",
                "title": "Eski arxiv: gripp emlash",
                "cardType": "boshqa",
                "cardDate": "2024-10-01",
                "studentName": "Laylo Saidova",
                "className": "4-B",
                "diagnosis": "Mavsumiy gripp emlash",
                "doctorName": "Poliklinika №3",
                "priority": "past",
                "status": "arxiv",
                "contact": "arxiv@maktab.uz",
                "note": "O‘tgan o‘quv yili emlash qaydnomasi.",
                "action": "Arxivga o‘tkazildi.",
            },
        ]
        for item in samples:
            eid = str(uuid.uuid4())
            now = _now().isoformat()
            self.entries[eid] = {
                "id": eid,
                "panelId": panel_id,
                "number": item["number"],
                "title": item["title"],
                "cardType": item["cardType"],
                "cardDate": item["cardDate"],
                "studentName": item["studentName"],
                "className": item["className"],
                "diagnosis": item["diagnosis"],
                "doctorName": item["doctorName"],
                "priority": item["priority"],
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

    def create_panel(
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
        pid = str(uuid.uuid4())
        code = _code()
        while self.panel_by_code(code):
            code = _code()
        row = {
            "id": pid,
            "name": clean_name,
            "school": clean_school,
            "code": code,
            "term": clean_term,
            "status": "ochiq",
            "staffId": staff["id"],
            "createdAt": _now().isoformat(),
        }
        self.panels[pid] = row
        return self._enrich_panel(row)

    def panels_for_staff(self, staff_id: str) -> list[dict[str, Any]]:
        return [p for p in self.panels.values() if p["staffId"] == staff_id]

    def panel_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.panels.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_entries(self, panel_id: str) -> list[dict[str, Any]]:
        rows = [r for r in self.entries.values() if r["panelId"] == panel_id]
        status_rank = {
            "yangi": 0,
            "tekshiruvda": 1,
            "kuzatuvda": 2,
            "tasdiqlangan": 3,
            "yopilgan": 4,
            "arxiv": 5,
        }
        priority_rank = {"yuqori": 0, "oddiy": 1, "past": 2}
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                priority_rank.get(r.get("priority", "oddiy"), 9),
                r["cardDate"],
                r["number"].lower(),
            ),
        )
        return rows

    def _enrich_panel(self, panel: dict[str, Any]) -> dict[str, Any]:
        return {
            **panel,
            "statusLabel": "Ochiq" if panel["status"] == "ochiq" else panel["status"],
        }

    def _enrich_entry(
        self,
        entry: dict[str, Any],
        *,
        public: bool = False,
    ) -> dict[str, Any]:
        card_type = entry.get("cardType") or "boshqa"
        status = entry.get("status") or "yangi"
        priority = entry.get("priority") or "oddiy"
        base = {
            **entry,
            "cardTypeLabel": CARD_TYPE_LABELS.get(card_type, card_type),
            "statusLabel": STATUS_LABELS.get(status, status),
            "priorityLabel": PRIORITY_LABELS.get(priority, priority),
            "isNew": status == "yangi",
            "isInReview": status == "tekshiruvda",
            "isApproved": status == "tasdiqlangan",
            "isWatching": status == "kuzatuvda",
            "isClosed": status == "yopilgan",
            "isArchived": status == "arxiv",
            "isHighPriority": priority == "yuqori",
            "isOpen": status in ("yangi", "tekshiruvda", "kuzatuvda", "tasdiqlangan"),
            "hasAction": bool((entry.get("action") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def add_entry_public(
        self,
        code: str,
        title: str,
        card_type: str = "asosiy",
        card_date: str = "",
        student_name: str = "",
        class_name: str = "",
        diagnosis: str = "",
        doctor_name: str = "",
        priority: str = "oddiy",
        contact: str = "",
        note: str = "",
        number: str = "",
    ) -> dict[str, Any]:
        panel = self.panel_by_code(code)
        if not panel:
            raise ValueError("Daftar kodi topilmadi")
        if panel["status"] != "ochiq":
            raise ValueError("Daftar yopiq")

        existing = self._sorted_entries(panel["id"])
        clean_number = (
            _norm_number(number) if number.strip() else _next_entry_number(existing)
        )
        clean_title = title.strip()
        clean_type = card_type.strip().lower()
        clean_date = _norm_date(card_date)
        clean_student = _norm_student(student_name)
        clean_class = _norm_class(class_name)
        clean_diagnosis = _norm_diagnosis(diagnosis)
        clean_doctor = _norm_doctor(doctor_name)
        clean_priority = priority.strip().lower()
        clean_contact = contact.strip()
        clean_note = note.strip()

        if len(clean_title) < 3:
            raise ValueError("Mavzu kerak")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_type not in CARD_TYPES:
            raise ValueError(
                "Tur: asosiy / chronik / allergiya / emlash / cheklov / boshqa"
            )
        if clean_priority not in PRIORITIES:
            raise ValueError("Ustuvorlik: past / oddiy / yuqori")
        if len(clean_contact) < 5:
            raise ValueError("Aloqa (telefon yoki email) kerak")
        if len(clean_contact) > 80:
            raise ValueError("Aloqa 80 belgidan oshmasin")
        if len(clean_note) < 3:
            raise ValueError("Izoh kamida 3 belgi")
        if len(clean_note) > 800:
            raise ValueError("Izoh 800 belgidan oshmasin")

        for existing_row in self.entries.values():
            if (
                existing_row["panelId"] == panel["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu yozuv raqami allaqachon bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "panelId": panel["id"],
            "number": clean_number,
            "title": clean_title,
            "cardType": clean_type,
            "cardDate": clean_date,
            "studentName": clean_student,
            "className": clean_class,
            "diagnosis": clean_diagnosis,
            "doctorName": clean_doctor,
            "priority": clean_priority,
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
        panel_id: str,
        title: str,
        card_type: str = "asosiy",
        card_date: str = "",
        student_name: str = "",
        class_name: str = "",
        diagnosis: str = "",
        doctor_name: str = "",
        priority: str = "oddiy",
        contact: str = "",
        note: str = "",
        number: str = "",
        status: str = "yangi",
    ) -> dict[str, Any]:
        panel = self.panels.get(panel_id)
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Daftar topilmadi yoki ruxsat yo‘q")

        result = self.add_entry_public(
            panel["code"],
            title,
            card_type,
            card_date,
            student_name,
            class_name,
            diagnosis,
            doctor_name,
            priority,
            contact,
            note,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / tekshiruvda / tasdiqlangan / "
                "kuzatuvda / yopilgan / arxiv"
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
        priority: str | None = None,
    ) -> dict[str, Any]:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Yozuv topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / tekshiruvda / tasdiqlangan / "
                "kuzatuvda / yopilgan / arxiv"
            )
        entry["status"] = clean_status
        if action is not None:
            clean_action = action.strip()
            if len(clean_action) > 600:
                raise ValueError("Qaror matni 600 belgidan oshmasin")
            entry["action"] = clean_action
        if priority is not None:
            clean_priority = priority.strip().lower()
            if clean_priority not in PRIORITIES:
                raise ValueError("Ustuvorlik: past / oddiy / yuqori")
            entry["priority"] = clean_priority
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Yozuv topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.entries[entry_id]

    def _type_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in CARD_TYPES}
        for entry in entries:
            counts[entry["cardType"]] = counts.get(entry["cardType"], 0) + 1
        return counts

    def _status_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for entry in entries:
            counts[entry["status"]] = counts.get(entry["status"], 0) + 1
        return counts

    def _priority_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in PRIORITIES}
        for entry in entries:
            counts[entry.get("priority", "oddiy")] = (
                counts.get(entry.get("priority", "oddiy"), 0) + 1
            )
        return counts

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "cardsCount": len(entries),
            "newCount": sum(1 for r in entries if r["status"] == "yangi"),
            "reviewCount": sum(1 for r in entries if r["status"] == "tekshiruvda"),
            "approvedCount": sum(1 for r in entries if r["status"] == "tasdiqlangan"),
            "watchCount": sum(1 for r in entries if r["status"] == "kuzatuvda"),
            "closedCount": sum(1 for r in entries if r["status"] == "yopilgan"),
            "archivedCount": sum(1 for r in entries if r["status"] == "arxiv"),
            "highPriorityCount": sum(
                1 for r in entries if r.get("priority") == "yuqori"
            ),
        }

    def public_panel_view(self, code: str) -> dict[str, Any] | None:
        panel = self.panel_by_code(code)
        if not panel:
            return None
        person = self.staff.get(panel.get("staffId", ""), {})
        raw = [
            r
            for r in self._sorted_entries(panel["id"])
            if r["status"] != "arxiv"
        ]
        entries = [self._enrich_entry(r, public=True) for r in raw]
        enriched = self._enrich_panel(panel)
        return {
            "panel": {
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
            "cardTypes": CARD_TYPES,
            "cardTypeLabels": CARD_TYPE_LABELS,
            "priorities": PRIORITIES,
            "priorityLabels": PRIORITY_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "typeCounts": self._type_counts(entries),
            "statusCounts": self._status_counts(entries),
            "priorityCounts": self._priority_counts(entries),
        }

    def staff_panels(self, staff: dict[str, Any]) -> dict[str, Any]:
        panels = self.panels_for_staff(staff["id"])
        payload = []
        for panel in panels:
            entries = [
                self._enrich_entry(r) for r in self._sorted_entries(panel["id"])
            ]
            enriched = self._enrich_panel(panel)
            payload.append(
                {
                    **enriched,
                    "entries": entries,
                    **self._counts(entries),
                    "typeCounts": self._type_counts(entries),
                    "statusCounts": self._status_counts(entries),
                    "priorityCounts": self._priority_counts(entries),
                }
            )
        return {
            "staff": staff,
            "panels": payload,
            "cardTypes": CARD_TYPES,
            "cardTypeLabels": CARD_TYPE_LABELS,
            "priorities": PRIORITIES,
            "priorityLabels": PRIORITY_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
