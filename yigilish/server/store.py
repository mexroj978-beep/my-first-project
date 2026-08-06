"""In-memory store for YIGILISH — ota-ona yig‘ilishi paneli."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


MEETING_TYPES = [
    "sinf",
    "umumiy",
    "mavzuli",
    "favqulodda",
    "onlayn",
    "yakka",
    "boshqa",
]

MEETING_TYPE_LABELS = {
    "sinf": "Sinf yig‘ilishi",
    "umumiy": "Umumiy yig‘ilish",
    "mavzuli": "Mavzuli",
    "favqulodda": "Favqulodda",
    "onlayn": "Onlayn",
    "yakka": "Yakka suhbat",
    "boshqa": "Boshqa",
}

STATUSES = [
    "rejalashtirilgan",
    "elon",
    "otkazilgan",
    "bayonnoma",
    "yopilgan",
    "arxiv",
]

STATUS_LABELS = {
    "rejalashtirilgan": "Rejalashtirilgan",
    "elon": "E’lon",
    "otkazilgan": "O‘tkazilgan",
    "bayonnoma": "Bayonnoma",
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
        raise ValueError("Yig‘ilish raqami kerak")
    if len(clean) > 40:
        raise ValueError("Yig‘ilish raqami 40 belgidan oshmasin")
    return clean


def _next_entry_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"YG-{seq:02d}/26"


def _parse_attendees(value: float | int | str) -> int:
    try:
        count = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("Ishtirokchi: butun son kerak") from exc
    if count < 0 or count > 200:
        raise ValueError("Ishtirokchi: 0–200 oralig‘ida")
    return count


def _norm_date(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Sana kerak")
    if len(clean) > 40:
        raise ValueError("Sana 40 belgidan oshmasin")
    return clean


def _norm_class(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Sinf / joy kerak")
    if len(clean) > 40:
        raise ValueError("Sinf 40 belgidan oshmasin")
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
            "name": "Zarina Abdullayeva",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        panel_id = str(uuid.uuid4())
        self.panels[panel_id] = {
            "id": panel_id,
            "name": "1-son maktab ota-ona yig‘ilishlari",
            "school": "1-son maktab",
            "code": "7AYGLS",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "YG-01/26",
                "title": "7-A chorak yakuni va uy vazifalari",
                "meetingType": "sinf",
                "meetingDate": "2026-03-12",
                "className": "7-A",
                "chair": "N. Rahimova",
                "attendees": 28,
                "status": "bayonnoma",
                "contact": "+998901110011",
                "note": "Chorak baholari, davomat va uy vazifa tartibi.",
                "action": "Ota-onalar imzoladi; keyingi uchrashuv aprelga.",
            },
            {
                "number": "YG-02/26",
                "title": "Maktab umumiy ota-ona majlisi",
                "meetingType": "umumiy",
                "meetingDate": "2026-04-05",
                "className": "Akt zal",
                "chair": "Direktor",
                "attendees": 120,
                "status": "elon",
                "contact": "+998907770022",
                "note": "Xavfsizlik, obuna va bahorgi tadbirlar.",
                "action": "E’lon doskasiga chiqarildi.",
            },
            {
                "number": "YG-03/26",
                "title": "9-sinflar: imtihonga tayyorgarlik",
                "meetingType": "mavzuli",
                "meetingDate": "2026-04-18",
                "className": "9-sinflar",
                "chair": "O‘rinbosar",
                "attendees": 45,
                "status": "rejalashtirilgan",
                "contact": "+998933330033",
                "note": "Imtihon jadvali, maslahat soatlari.",
                "action": "",
            },
            {
                "number": "YG-04/26",
                "title": "Favqulodda: transport o‘zgarishi",
                "meetingType": "favqulodda",
                "meetingDate": "2026-02-20",
                "className": "Barcha sinflar",
                "chair": "Z. Abdullayeva",
                "attendees": 60,
                "status": "otkazilgan",
                "contact": "+998944440044",
                "note": "Avtobus marshruti va kutish joyi.",
                "action": "Yangi jadval tarqatildi.",
            },
            {
                "number": "YG-05/26",
                "title": "Onlayn: 5-B o‘qish odatlari",
                "meetingType": "onlayn",
                "meetingDate": "2026-03-28",
                "className": "5-B",
                "chair": "L. Ahmedova",
                "attendees": 18,
                "status": "yopilgan",
                "contact": "ofis@maktab.uz",
                "note": "Zoom havolasi va kun tartibi yuborildi.",
                "action": "Yig‘ilish yopildi.",
            },
            {
                "number": "YG-06/26",
                "title": "O‘tgan yil 11-sinf bitiruv majlisi",
                "meetingType": "umumiy",
                "meetingDate": "2025-05-30",
                "className": "11-sinflar",
                "chair": "Direktor",
                "attendees": 90,
                "status": "arxiv",
                "contact": "arxiv@maktab.uz",
                "note": "Bitiruv va hujjatlar.",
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
                "meetingType": item["meetingType"],
                "meetingDate": item["meetingDate"],
                "className": item["className"],
                "chair": item["chair"],
                "attendees": item["attendees"],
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
            raise ValueError("Panel va maktab nomi kerak")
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
            "rejalashtirilgan": 0,
            "elon": 1,
            "otkazilgan": 2,
            "bayonnoma": 3,
            "yopilgan": 4,
            "arxiv": 5,
        }
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                r["meetingDate"],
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
        meeting_type = entry.get("meetingType") or "boshqa"
        status = entry.get("status") or "rejalashtirilgan"
        attendees = int(entry.get("attendees") or 0)
        base = {
            **entry,
            "meetingTypeLabel": MEETING_TYPE_LABELS.get(meeting_type, meeting_type),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isPlanned": status == "rejalashtirilgan",
            "isAnnounced": status == "elon",
            "isHeld": status == "otkazilgan",
            "hasProtocol": status == "bayonnoma",
            "isClosed": status == "yopilgan",
            "isArchived": status == "arxiv",
            "isOpen": status
            in ("rejalashtirilgan", "elon", "otkazilgan", "bayonnoma"),
            "hasAttendees": attendees > 0,
            "hasAction": bool((entry.get("action") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def add_entry_public(
        self,
        code: str,
        title: str,
        meeting_type: str = "sinf",
        meeting_date: str = "",
        class_name: str = "",
        chair: str = "",
        attendees: float | int | str = 0,
        contact: str = "",
        note: str = "",
        number: str = "",
    ) -> dict[str, Any]:
        panel = self.panel_by_code(code)
        if not panel:
            raise ValueError("Panel kodi topilmadi")
        if panel["status"] != "ochiq":
            raise ValueError("Panel yopiq")

        existing = self._sorted_entries(panel["id"])
        clean_number = (
            _norm_number(number) if number.strip() else _next_entry_number(existing)
        )
        clean_title = title.strip()
        clean_type = meeting_type.strip().lower()
        clean_date = _norm_date(meeting_date)
        clean_class = _norm_class(class_name)
        clean_chair = chair.strip()
        clean_attendees = _parse_attendees(attendees)
        clean_contact = contact.strip()
        clean_note = note.strip()

        if len(clean_title) < 3:
            raise ValueError("Mavzu kerak")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_type not in MEETING_TYPES:
            raise ValueError(
                "Tur: sinf / umumiy / mavzuli / favqulodda / "
                "onlayn / yakka / boshqa"
            )
        if len(clean_chair) < 2:
            raise ValueError("Rais / sinf rahbari kerak")
        if len(clean_chair) > 80:
            raise ValueError("Rais 80 belgidan oshmasin")
        if len(clean_contact) < 5:
            raise ValueError("Aloqa (telefon yoki email) kerak")
        if len(clean_contact) > 80:
            raise ValueError("Aloqa 80 belgidan oshmasin")
        if len(clean_note) < 3:
            raise ValueError("Kun tartibi kamida 3 belgi")
        if len(clean_note) > 800:
            raise ValueError("Kun tartibi 800 belgidan oshmasin")

        for existing_row in self.entries.values():
            if (
                existing_row["panelId"] == panel["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu yig‘ilish raqami allaqachon bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "panelId": panel["id"],
            "number": clean_number,
            "title": clean_title,
            "meetingType": clean_type,
            "meetingDate": clean_date,
            "className": clean_class,
            "chair": clean_chair,
            "attendees": clean_attendees,
            "status": "rejalashtirilgan",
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
        meeting_type: str = "sinf",
        meeting_date: str = "",
        class_name: str = "",
        chair: str = "",
        attendees: float | int | str = 0,
        contact: str = "",
        note: str = "",
        number: str = "",
        status: str = "rejalashtirilgan",
    ) -> dict[str, Any]:
        panel = self.panels.get(panel_id)
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Panel topilmadi yoki ruxsat yo‘q")

        result = self.add_entry_public(
            panel["code"],
            title,
            meeting_type,
            meeting_date,
            class_name,
            chair,
            attendees,
            contact,
            note,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: rejalashtirilgan / elon / otkazilgan / "
                "bayonnoma / yopilgan / arxiv"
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
        attendees: float | int | str | None = None,
    ) -> dict[str, Any]:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Yig‘ilish topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: rejalashtirilgan / elon / otkazilgan / "
                "bayonnoma / yopilgan / arxiv"
            )
        entry["status"] = clean_status
        if action is not None:
            clean_action = action.strip()
            if len(clean_action) > 600:
                raise ValueError("Qaror matni 600 belgidan oshmasin")
            entry["action"] = clean_action
        if attendees is not None:
            entry["attendees"] = _parse_attendees(attendees)
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Yig‘ilish topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.entries[entry_id]

    def _type_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in MEETING_TYPES}
        for entry in entries:
            counts[entry["meetingType"]] = counts.get(entry["meetingType"], 0) + 1
        return counts

    def _status_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for entry in entries:
            counts[entry["status"]] = counts.get(entry["status"], 0) + 1
        return counts

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, Any]:
        attendees_total = sum(int(r.get("attendees") or 0) for r in entries)
        return {
            "meetingsCount": len(entries),
            "plannedCount": sum(
                1 for r in entries if r["status"] == "rejalashtirilgan"
            ),
            "announcedCount": sum(1 for r in entries if r["status"] == "elon"),
            "heldCount": sum(1 for r in entries if r["status"] == "otkazilgan"),
            "protocolCount": sum(1 for r in entries if r["status"] == "bayonnoma"),
            "closedCount": sum(1 for r in entries if r["status"] == "yopilgan"),
            "archivedCount": sum(1 for r in entries if r["status"] == "arxiv"),
            "attendeesTotal": attendees_total,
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
            "meetingTypes": MEETING_TYPES,
            "meetingTypeLabels": MEETING_TYPE_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "typeCounts": self._type_counts(entries),
            "statusCounts": self._status_counts(entries),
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
                }
            )
        return {
            "staff": staff,
            "panels": payload,
            "meetingTypes": MEETING_TYPES,
            "meetingTypeLabels": MEETING_TYPE_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
