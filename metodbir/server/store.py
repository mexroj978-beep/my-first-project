"""In-memory store for METODBIR — maktab metodbirlashma paneli."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


MEETING_TYPES = [
    "navbatdagi",
    "ochiq_dars",
    "seminar",
    "trening",
    "tahlil",
    "reja_muhokama",
    "boshqa",
]

MEETING_TYPE_LABELS = {
    "navbatdagi": "Navbatdagi",
    "ochiq_dars": "Ochiq dars",
    "seminar": "Seminar",
    "trening": "Trening",
    "tahlil": "Tahlil",
    "reja_muhokama": "Reja muhokama",
    "boshqa": "Boshqa",
}

STATUSES = [
    "rejalashtirilgan",
    "otkazilgan",
    "bayonnoma",
    "tasdiqlangan",
    "yopilgan",
    "arxiv",
]

STATUS_LABELS = {
    "rejalashtirilgan": "Rejalashtirilgan",
    "otkazilgan": "O‘tkazilgan",
    "bayonnoma": "Bayonnoma",
    "tasdiqlangan": "Tasdiqlangan",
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
    return f"MB-{seq:02d}/26"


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
        raise ValueError("Sana / muddat kerak")
    if len(clean) > 40:
        raise ValueError("Sana 40 belgidan oshmasin")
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
            "name": "1-son maktab metodbirlashma",
            "school": "1-son maktab",
            "code": "7AMETD",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "MB-01/26",
                "title": "Matematika — III chorak ish rejasini tasdiqlash",
                "meetingType": "navbatdagi",
                "date": "2026-02-10",
                "chair": "N. Rahimova",
                "secretary": "J. Aliyev",
                "subjectGroup": "Matematika",
                "attendees": 12,
                "status": "tasdiqlangan",
                "contact": "+998901110011",
                "note": "Choraklik reja, ochiq dars grafigi, mentorlik juftliklari.",
                "action": "Reja tasdiqlandi; ochiq dars 20-fevralga belgilandi.",
            },
            {
                "number": "MB-02/26",
                "title": "Ona tili — matn tahlili ochiq darsi",
                "meetingType": "ochiq_dars",
                "date": "2026-02-18",
                "chair": "M. Yusupova",
                "secretary": "S. Ergasheva",
                "subjectGroup": "Ona tili",
                "attendees": 9,
                "status": "bayonnoma",
                "contact": "+998907770022",
                "note": "7-B sinf. Kuzatuv varaqasi va muhokama savollari.",
                "action": "Bayonnoma tayyorlanmoqda.",
            },
            {
                "number": "MB-03/26",
                "title": "Fizika — laboratoriya xavfsizligi seminari",
                "meetingType": "seminar",
                "date": "2026-03-05",
                "chair": "A. Karimov",
                "secretary": "L. Ahmedova",
                "subjectGroup": "Fizika",
                "attendees": 14,
                "status": "otkazilgan",
                "contact": "+998933330033",
                "note": "Laboratoriya qoidalari, sinov ishlari namunalari.",
                "action": "Yo‘riqnoma tarqatildi.",
            },
            {
                "number": "MB-04/26",
                "title": "Ingliz tili — listening metodikasi treningi",
                "meetingType": "trening",
                "date": "2026-03-20",
                "chair": "L. Ahmedova",
                "secretary": "G. Toshmatova",
                "subjectGroup": "Ingliz tili",
                "attendees": 11,
                "status": "rejalashtirilgan",
                "contact": "+998944440044",
                "note": "Audio materiallar banki va baholash rubrikasi.",
                "action": "",
            },
            {
                "number": "MB-05/26",
                "title": "Tarix — o‘zaro tashrif tahlili",
                "meetingType": "tahlil",
                "date": "2026-01-28",
                "chair": "S. Ergasheva",
                "secretary": "B. Saidov",
                "subjectGroup": "Tarix",
                "attendees": 8,
                "status": "yopilgan",
                "contact": "ofis@maktab.uz",
                "note": "Ikki ochiq dars tahlili va tavsiyalar.",
                "action": "Tavsiyalar jurnalga kiritildi.",
            },
            {
                "number": "MB-06/26",
                "title": "Kimyo — eski yil yakuniy majlisi",
                "meetingType": "reja_muhokama",
                "date": "2025-05-30",
                "chair": "Yangi o‘qituvchi",
                "secretary": "Mentor",
                "subjectGroup": "Kimyo",
                "attendees": 7,
                "status": "arxiv",
                "contact": "arxiv@maktab.uz",
                "note": "O‘tgan o‘quv yili yakuni — arxiv.",
                "action": "Yangi yilga ko‘chirilmadi.",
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
                "date": item["date"],
                "chair": item["chair"],
                "secretary": item["secretary"],
                "subjectGroup": item["subjectGroup"],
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
            "otkazilgan": 1,
            "bayonnoma": 2,
            "tasdiqlangan": 3,
            "yopilgan": 4,
            "arxiv": 5,
        }
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                r["date"],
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
            "isHeld": status == "otkazilgan",
            "isProtocol": status == "bayonnoma",
            "isApproved": status == "tasdiqlangan",
            "isClosed": status == "yopilgan",
            "isArchived": status == "arxiv",
            "isOpen": status
            in ("rejalashtirilgan", "otkazilgan", "bayonnoma", "tasdiqlangan"),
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
        meeting_type: str = "navbatdagi",
        date: str = "",
        chair: str = "",
        secretary: str = "",
        subject_group: str = "",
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
        clean_date = _norm_date(date)
        clean_chair = chair.strip()
        clean_secretary = secretary.strip()
        clean_group = subject_group.strip()
        clean_attendees = _parse_attendees(attendees)
        clean_contact = contact.strip()
        clean_note = note.strip()

        if len(clean_title) < 3:
            raise ValueError("Mavzu / yig‘ilish nomi kerak")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_type not in MEETING_TYPES:
            raise ValueError(
                "Tur: navbatdagi / ochiq_dars / seminar / trening / "
                "tahlil / reja_muhokama / boshqa"
            )
        if len(clean_chair) < 2:
            raise ValueError("Rais kerak")
        if len(clean_chair) > 80:
            raise ValueError("Rais 80 belgidan oshmasin")
        if len(clean_secretary) < 2:
            raise ValueError("Kotib kerak")
        if len(clean_secretary) > 80:
            raise ValueError("Kotib 80 belgidan oshmasin")
        if len(clean_group) < 2:
            raise ValueError("Fan guruhi kerak")
        if len(clean_group) > 60:
            raise ValueError("Fan guruhi 60 belgidan oshmasin")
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
            "date": clean_date,
            "chair": clean_chair,
            "secretary": clean_secretary,
            "subjectGroup": clean_group,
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
        meeting_type: str = "navbatdagi",
        date: str = "",
        chair: str = "",
        secretary: str = "",
        subject_group: str = "",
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
            date,
            chair,
            secretary,
            subject_group,
            attendees,
            contact,
            note,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: rejalashtirilgan / otkazilgan / bayonnoma / "
                "tasdiqlangan / yopilgan / arxiv"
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
                "Holat: rejalashtirilgan / otkazilgan / bayonnoma / "
                "tasdiqlangan / yopilgan / arxiv"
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
            "heldCount": sum(1 for r in entries if r["status"] == "otkazilgan"),
            "protocolCount": sum(1 for r in entries if r["status"] == "bayonnoma"),
            "approvedCount": sum(1 for r in entries if r["status"] == "tasdiqlangan"),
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
