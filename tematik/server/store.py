"""In-memory store for TEMATIK — maktab tematik reja."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


PLAN_TYPES = [
    "chorak",
    "yillik",
    "blok",
    "modul",
    "fan_guruhi",
    "sinf_guruhi",
    "boshqa",
]

PLAN_TYPE_LABELS = {
    "chorak": "Choraklik",
    "yillik": "Yillik",
    "blok": "Blok",
    "modul": "Modul",
    "fan_guruhi": "Fan guruhi",
    "sinf_guruhi": "Sinf guruhi",
    "boshqa": "Boshqa",
}

STATUSES = [
    "loyiha",
    "korib_chiqilmoqda",
    "tasdiqlangan",
    "amalda",
    "yopilgan",
    "arxiv",
]

STATUS_LABELS = {
    "loyiha": "Loyiha",
    "korib_chiqilmoqda": "Ko‘rib chiqilmoqda",
    "tasdiqlangan": "Tasdiqlangan",
    "amalda": "Amalda",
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
        raise ValueError("Reja raqami kerak")
    if len(clean) > 40:
        raise ValueError("Reja raqami 40 belgidan oshmasin")
    return clean


def _next_entry_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"TM-{seq:02d}/26"


def _parse_hours(value: float | int | str) -> int:
    try:
        hours = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("Soat: butun son kerak") from exc
    if hours < 0 or hours > 500:
        raise ValueError("Soat: 0–500 oralig‘ida")
    return hours


def _norm_period(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Davr (chorak / muddat) kerak")
    if len(clean) > 40:
        raise ValueError("Davr 40 belgidan oshmasin")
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
            "name": "Dilnoza Karimova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        panel_id = str(uuid.uuid4())
        self.panels[panel_id] = {
            "id": panel_id,
            "name": "1-son maktab tematik rejalar",
            "school": "1-son maktab",
            "code": "7ATEMT",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "TM-01/26",
                "title": "Algebra — kvadrat tenglamalar bloki",
                "planType": "chorak",
                "period": "III chorak",
                "teacher": "J. Aliyev",
                "coordinator": "Metodbirlashma raisi",
                "subject": "Matematika",
                "className": "9-A",
                "hours": 24,
                "status": "tasdiqlangan",
                "contact": "+998901110011",
                "note": "24 soat: tushuncha, yechim usullari, mustahkamlash.",
                "action": "Direktor tasdiqladi — amalga oshirishga ruxsat.",
            },
            {
                "number": "TM-02/26",
                "title": "Ona tili — matn tahlili moduli",
                "planType": "modul",
                "period": "2026-02 — 2026-03",
                "teacher": "M. Yusupova",
                "coordinator": "Fan rahbari",
                "subject": "Ona tili",
                "className": "7-B",
                "hours": 16,
                "status": "korib_chiqilmoqda",
                "contact": "+998907770022",
                "note": "Adabiy matnlar va yozma ishlar ketma-ketligi.",
                "action": "",
            },
            {
                "number": "TM-03/26",
                "title": "Fizika — elektr zanjiri bloki",
                "planType": "blok",
                "period": "II chorak",
                "teacher": "A. Karimov",
                "coordinator": "Zam. direktor",
                "subject": "Fizika",
                "className": "8-A",
                "hours": 18,
                "status": "amalda",
                "contact": "+998933330033",
                "note": "Laboratoriya soatlari alohida belgilangan.",
                "action": "Laboratoriya xavfsizligi yo‘riqnomasi qo‘shildi.",
            },
            {
                "number": "TM-04/26",
                "title": "Tarix — Buyuk ipak yo‘li",
                "planType": "yillik",
                "period": "2025–2026",
                "teacher": "S. Ergasheva",
                "coordinator": "Direktor",
                "subject": "Tarix",
                "className": "10-A",
                "hours": 68,
                "status": "yopilgan",
                "contact": "ofis@maktab.uz",
                "note": "Yillik tematik reja — barcha choraklar qamrab olindi.",
                "action": "Yil yakunida arxivga o‘tkazildi.",
            },
            {
                "number": "TM-05/26",
                "title": "Ingliz tili — listening moduli",
                "planType": "fan_guruhi",
                "period": "IV chorak",
                "teacher": "L. Ahmedova",
                "coordinator": "Metodist",
                "subject": "Ingliz tili",
                "className": "6–7",
                "hours": 12,
                "status": "loyiha",
                "contact": "+998944440044",
                "note": "Fan guruhi uchun birlashtirilgan listening moduli.",
                "action": "",
            },
            {
                "number": "TM-06/26",
                "title": "Kimyo — eski tematik reja",
                "planType": "sinf_guruhi",
                "period": "2024–2025",
                "teacher": "Yangi o‘qituvchi",
                "coordinator": "Mentor",
                "subject": "Kimyo",
                "className": "9-B",
                "hours": 34,
                "status": "arxiv",
                "contact": "arxiv@maktab.uz",
                "note": "O‘tgan o‘quv yili — arxiv.",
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
                "planType": item["planType"],
                "period": item["period"],
                "teacher": item["teacher"],
                "coordinator": item["coordinator"],
                "subject": item["subject"],
                "className": item["className"],
                "hours": item["hours"],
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
            "loyiha": 0,
            "korib_chiqilmoqda": 1,
            "tasdiqlangan": 2,
            "amalda": 3,
            "yopilgan": 4,
            "arxiv": 5,
        }
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                r["period"],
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
        plan_type = entry.get("planType") or "boshqa"
        status = entry.get("status") or "loyiha"
        hours = int(entry.get("hours") or 0)
        base = {
            **entry,
            "planTypeLabel": PLAN_TYPE_LABELS.get(plan_type, plan_type),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isDraft": status == "loyiha",
            "isReviewing": status == "korib_chiqilmoqda",
            "isApproved": status == "tasdiqlangan",
            "isActive": status == "amalda",
            "isClosed": status == "yopilgan",
            "isArchived": status == "arxiv",
            "isOpen": status
            in ("loyiha", "korib_chiqilmoqda", "tasdiqlangan", "amalda"),
            "hasHours": hours > 0,
            "hasAction": bool((entry.get("action") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def add_entry_public(
        self,
        code: str,
        title: str,
        plan_type: str = "chorak",
        period: str = "",
        teacher: str = "",
        coordinator: str = "",
        subject: str = "",
        class_name: str = "",
        hours: float | int | str = 0,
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
        clean_type = plan_type.strip().lower()
        clean_period = _norm_period(period)
        clean_teacher = teacher.strip()
        clean_coordinator = coordinator.strip()
        clean_subject = subject.strip()
        clean_class = class_name.strip()
        clean_hours = _parse_hours(hours)
        clean_contact = contact.strip()
        clean_note = note.strip()

        if len(clean_title) < 3:
            raise ValueError("Mavzu / reja nomi kerak")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_type not in PLAN_TYPES:
            raise ValueError(
                "Tur: chorak / yillik / blok / modul / "
                "fan_guruhi / sinf_guruhi / boshqa"
            )
        if len(clean_teacher) < 2:
            raise ValueError("Muallif (o‘qituvchi) kerak")
        if len(clean_teacher) > 80:
            raise ValueError("Muallif 80 belgidan oshmasin")
        if len(clean_coordinator) < 2:
            raise ValueError("Koordinator kerak")
        if len(clean_coordinator) > 80:
            raise ValueError("Koordinator 80 belgidan oshmasin")
        if len(clean_subject) < 2:
            raise ValueError("Fan kerak")
        if len(clean_subject) > 60:
            raise ValueError("Fan 60 belgidan oshmasin")
        if len(clean_class) < 1:
            raise ValueError("Sinf kerak")
        if len(clean_class) > 20:
            raise ValueError("Sinf 20 belgidan oshmasin")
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
                raise ValueError("Shu reja raqami allaqachon bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "panelId": panel["id"],
            "number": clean_number,
            "title": clean_title,
            "planType": clean_type,
            "period": clean_period,
            "teacher": clean_teacher,
            "coordinator": clean_coordinator,
            "subject": clean_subject,
            "className": clean_class,
            "hours": clean_hours,
            "status": "loyiha",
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
        plan_type: str = "chorak",
        period: str = "",
        teacher: str = "",
        coordinator: str = "",
        subject: str = "",
        class_name: str = "",
        hours: float | int | str = 0,
        contact: str = "",
        note: str = "",
        number: str = "",
        status: str = "loyiha",
    ) -> dict[str, Any]:
        panel = self.panels.get(panel_id)
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Panel topilmadi yoki ruxsat yo‘q")

        result = self.add_entry_public(
            panel["code"],
            title,
            plan_type,
            period,
            teacher,
            coordinator,
            subject,
            class_name,
            hours,
            contact,
            note,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: loyiha / korib_chiqilmoqda / tasdiqlangan / "
                "amalda / yopilgan / arxiv"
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
        hours: float | int | str | None = None,
    ) -> dict[str, Any]:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Reja topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: loyiha / korib_chiqilmoqda / tasdiqlangan / "
                "amalda / yopilgan / arxiv"
            )
        entry["status"] = clean_status
        if action is not None:
            clean_action = action.strip()
            if len(clean_action) > 600:
                raise ValueError("Izoh matni 600 belgidan oshmasin")
            entry["action"] = clean_action
        if hours is not None:
            entry["hours"] = _parse_hours(hours)
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Reja topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.entries[entry_id]

    def _type_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in PLAN_TYPES}
        for entry in entries:
            counts[entry["planType"]] = counts.get(entry["planType"], 0) + 1
        return counts

    def _status_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for entry in entries:
            counts[entry["status"]] = counts.get(entry["status"], 0) + 1
        return counts

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, Any]:
        hours_total = sum(int(r.get("hours") or 0) for r in entries)
        return {
            "plansCount": len(entries),
            "draftCount": sum(1 for r in entries if r["status"] == "loyiha"),
            "reviewingCount": sum(
                1 for r in entries if r["status"] == "korib_chiqilmoqda"
            ),
            "approvedCount": sum(1 for r in entries if r["status"] == "tasdiqlangan"),
            "activeCount": sum(1 for r in entries if r["status"] == "amalda"),
            "closedCount": sum(1 for r in entries if r["status"] == "yopilgan"),
            "archivedCount": sum(1 for r in entries if r["status"] == "arxiv"),
            "hoursTotal": hours_total,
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
            "planTypes": PLAN_TYPES,
            "planTypeLabels": PLAN_TYPE_LABELS,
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
            "planTypes": PLAN_TYPES,
            "planTypeLabels": PLAN_TYPE_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
