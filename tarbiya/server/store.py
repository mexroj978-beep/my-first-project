"""In-memory store for TARBIYA — maktab tarbiya jurnali."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


ACTIVITY_TYPES = [
    "suhbat",
    "tadbir",
    "qadriyat",
    "mehnat",
    "vatanparvarlik",
    "boshqa",
]

ACTIVITY_TYPE_LABELS = {
    "suhbat": "Tarbiyaviy suhbat",
    "tadbir": "Tadbir",
    "qadriyat": "Qadriyat darsi",
    "mehnat": "Mehnat / xizmat",
    "vatanparvarlik": "Vatanparvarlik",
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
    "rejalashtirilgan",
    "otkazilgan",
    "baholangan",
    "yopilgan",
    "arxiv",
]

STATUS_LABELS = {
    "yangi": "Yangi",
    "rejalashtirilgan": "Rejalashtirilgan",
    "otkazilgan": "O‘tkazilgan",
    "baholangan": "Baholangan",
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
    return f"TB-{seq:02d}/26"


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
        raise ValueError("O‘quvchi / guruh kerak")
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


def _norm_direction(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Yo‘nalish kerak")
    if len(clean) > 120:
        raise ValueError("Yo‘nalish 120 belgidan oshmasin")
    return clean


def _norm_mentor(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Tarbiyachi kerak")
    if len(clean) > 80:
        raise ValueError("Tarbiyachi 80 belgidan oshmasin")
    return clean


class Store:
    def __init__(self) -> None:
        self.staff: dict[str, dict[str, Any]] = {}
        self.panels: dict[str, dict[str, Any]] = {}
        self.entries: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}
        self._seed()

    def _seed(self) -> None:
        staff_id = str(uuid.uuid4())
        self.staff[staff_id] = {
            "id": staff_id,
            "name": "Gulnora Toshmatova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        panel_id = str(uuid.uuid4())
        self.panels[panel_id] = {
            "id": panel_id,
            "name": "1-son maktab tarbiya jurnali",
            "school": "1-son maktab",
            "code": "7ATRBY",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "TB-01/26",
                "title": "Halollik haqida suhbat",
                "activityType": "suhbat",
                "eventDate": "2026-01-20",
                "studentName": "7-A sinf",
                "className": "7-A",
                "direction": "Halollik va rostgo‘ylik",
                "mentorName": "Gulnora Toshmatova",
                "priority": "oddiy",
                "status": "baholangan",
                "contact": "+998901110011",
                "note": "Sinfda hayotiy misollar bilan ochiq suhbat o‘tkazildi.",
                "action": "Keyingi oyda amaliy topshiriq berildi.",
            },
            {
                "number": "TB-02/26",
                "title": "Navro‘z bayrami tadbiri",
                "activityType": "tadbir",
                "eventDate": "2026-03-21",
                "studentName": "Butun maktab",
                "className": "5–9",
                "direction": "Milliy an’analar",
                "mentorName": "Madina Karimova",
                "priority": "yuqori",
                "status": "rejalashtirilgan",
                "contact": "madina@maktab.uz",
                "note": "Sahna chiqishlari va sumalak tayyorlash.",
                "action": "",
            },
            {
                "number": "TB-03/26",
                "title": "Mehnatsevarlik darsi",
                "activityType": "qadriyat",
                "eventDate": "2026-02-12",
                "studentName": "Aziz Karimov",
                "className": "6-B",
                "direction": "Mehnatsevarlik",
                "mentorName": "Sardor Yusupov",
                "priority": "oddiy",
                "status": "otkazilgan",
                "contact": "+998933330033",
                "note": "Kutubxona tartibiga yordam berish topshirig‘i.",
                "action": "Foto hisobot olingan.",
            },
            {
                "number": "TB-04/26",
                "title": "Hovli tozalash kuni",
                "activityType": "mehnat",
                "eventDate": "2026-04-05",
                "studentName": "8-A va 8-B",
                "className": "8",
                "direction": "Jamoaviylik",
                "mentorName": "Olim Bekmurodov",
                "priority": "yuqori",
                "status": "yangi",
                "contact": "+998944440044",
                "note": "Bahorgi hashar: daraxt atrofi va sport maydoni.",
                "action": "",
            },
            {
                "number": "TB-05/26",
                "title": "Mustaqillik kuni uchrashuvi",
                "activityType": "vatanparvarlik",
                "eventDate": "2025-09-01",
                "studentName": "9-A",
                "className": "9-A",
                "direction": "Vatanparvarlik",
                "mentorName": "Dilnoza Aliyeva",
                "priority": "yuqori",
                "status": "yopilgan",
                "contact": "dilnoza@maktab.uz",
                "note": "Faxriy o‘qituvchi bilan uchrashuv.",
                "action": "Insho tanlovi e’lon qilindi.",
            },
            {
                "number": "TB-06/26",
                "title": "Eski arxiv: ota-ona kuni",
                "activityType": "boshqa",
                "eventDate": "2024-05-15",
                "studentName": "4-B",
                "className": "4-B",
                "direction": "Oilaviy qadriyatlar",
                "mentorName": "Laylo Saidova",
                "priority": "past",
                "status": "arxiv",
                "contact": "arxiv@maktab.uz",
                "note": "O‘tgan o‘quv yili tadbiri.",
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
                "activityType": item["activityType"],
                "eventDate": item["eventDate"],
                "studentName": item["studentName"],
                "className": item["className"],
                "direction": item["direction"],
                "mentorName": item["mentorName"],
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
            raise ValueError("Jurnal va maktab nomi kerak")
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
            "rejalashtirilgan": 1,
            "otkazilgan": 2,
            "baholangan": 3,
            "yopilgan": 4,
            "arxiv": 5,
        }
        priority_rank = {"yuqori": 0, "oddiy": 1, "past": 2}
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                priority_rank.get(r.get("priority", "oddiy"), 9),
                r["eventDate"],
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
        activity_type = entry.get("activityType") or "boshqa"
        status = entry.get("status") or "yangi"
        priority = entry.get("priority") or "oddiy"
        base = {
            **entry,
            "activityTypeLabel": ACTIVITY_TYPE_LABELS.get(activity_type, activity_type),
            "statusLabel": STATUS_LABELS.get(status, status),
            "priorityLabel": PRIORITY_LABELS.get(priority, priority),
            "isNew": status == "yangi",
            "isPlanned": status == "rejalashtirilgan",
            "isHeld": status == "otkazilgan",
            "isScored": status == "baholangan",
            "isClosed": status == "yopilgan",
            "isArchived": status == "arxiv",
            "isHighPriority": priority == "yuqori",
            "isOpen": status in ("yangi", "rejalashtirilgan", "otkazilgan", "baholangan"),
            "hasAction": bool((entry.get("action") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def add_entry_public(
        self,
        code: str,
        title: str,
        activity_type: str = "suhbat",
        event_date: str = "",
        student_name: str = "",
        class_name: str = "",
        direction: str = "",
        mentor_name: str = "",
        priority: str = "oddiy",
        contact: str = "",
        note: str = "",
        number: str = "",
    ) -> dict[str, Any]:
        panel = self.panel_by_code(code)
        if not panel:
            raise ValueError("Jurnal kodi topilmadi")
        if panel["status"] != "ochiq":
            raise ValueError("Jurnal yopiq")

        existing = self._sorted_entries(panel["id"])
        clean_number = (
            _norm_number(number) if number.strip() else _next_entry_number(existing)
        )
        clean_title = title.strip()
        clean_type = activity_type.strip().lower()
        clean_date = _norm_date(event_date)
        clean_student = _norm_student(student_name)
        clean_class = _norm_class(class_name)
        clean_direction = _norm_direction(direction)
        clean_mentor = _norm_mentor(mentor_name)
        clean_priority = priority.strip().lower()
        clean_contact = contact.strip()
        clean_note = note.strip()

        if len(clean_title) < 3:
            raise ValueError("Mavzu kerak")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_type not in ACTIVITY_TYPES:
            raise ValueError(
                "Tur: suhbat / tadbir / qadriyat / mehnat / vatanparvarlik / boshqa"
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
            "activityType": clean_type,
            "eventDate": clean_date,
            "studentName": clean_student,
            "className": clean_class,
            "direction": clean_direction,
            "mentorName": clean_mentor,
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
        activity_type: str = "suhbat",
        event_date: str = "",
        student_name: str = "",
        class_name: str = "",
        direction: str = "",
        mentor_name: str = "",
        priority: str = "oddiy",
        contact: str = "",
        note: str = "",
        number: str = "",
        status: str = "yangi",
    ) -> dict[str, Any]:
        panel = self.panels.get(panel_id)
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Jurnal topilmadi yoki ruxsat yo‘q")

        result = self.add_entry_public(
            panel["code"],
            title,
            activity_type,
            event_date,
            student_name,
            class_name,
            direction,
            mentor_name,
            priority,
            contact,
            note,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / rejalashtirilgan / otkazilgan / "
                "baholangan / yopilgan / arxiv"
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
                "Holat: yangi / rejalashtirilgan / otkazilgan / "
                "baholangan / yopilgan / arxiv"
            )
        entry["status"] = clean_status
        if action is not None:
            clean_action = action.strip()
            if len(clean_action) > 600:
                raise ValueError("Xulosa matni 600 belgidan oshmasin")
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
        counts = {s: 0 for s in ACTIVITY_TYPES}
        for entry in entries:
            counts[entry["activityType"]] = counts.get(entry["activityType"], 0) + 1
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
            "recordsCount": len(entries),
            "newCount": sum(1 for r in entries if r["status"] == "yangi"),
            "plannedCount": sum(1 for r in entries if r["status"] == "rejalashtirilgan"),
            "heldCount": sum(1 for r in entries if r["status"] == "otkazilgan"),
            "scoredCount": sum(1 for r in entries if r["status"] == "baholangan"),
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
            "activityTypes": ACTIVITY_TYPES,
            "activityTypeLabels": ACTIVITY_TYPE_LABELS,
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
            "activityTypes": ACTIVITY_TYPES,
            "activityTypeLabels": ACTIVITY_TYPE_LABELS,
            "priorities": PRIORITIES,
            "priorityLabels": PRIORITY_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
