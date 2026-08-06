"""In-memory store for TAHLIL — maktab dars tahlili."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


VISIT_TYPES = [
    "ochiq_dars",
    "ozaro_tashrif",
    "nazorat",
    "attestat",
    "demo",
    "mentorlik",
    "boshqa",
]

VISIT_TYPE_LABELS = {
    "ochiq_dars": "Ochiq dars",
    "ozaro_tashrif": "O‘zaro tashrif",
    "nazorat": "Nazorat",
    "attestat": "Attestat",
    "demo": "Demo dars",
    "mentorlik": "Mentorlik",
    "boshqa": "Boshqa",
}

STATUSES = [
    "loyiha",
    "baholangan",
    "muhokamada",
    "tasdiqlangan",
    "yopilgan",
    "arxiv",
]

STATUS_LABELS = {
    "loyiha": "Loyiha",
    "baholangan": "Baholangan",
    "muhokamada": "Muhokamada",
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
        raise ValueError("Tahlil raqami kerak")
    if len(clean) > 40:
        raise ValueError("Tahlil raqami 40 belgidan oshmasin")
    return clean


def _next_entry_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"T-{seq:02d}/26"


def _parse_score(value: float | int | str) -> int:
    try:
        score = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("Baho: butun son kerak") from exc
    if score < 0 or score > 100:
        raise ValueError("Baho: 0–100 oralig‘ida")
    return score


def _norm_date(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Dars sanasi kerak")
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
            "name": "Nilufar Qodirova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        panel_id = str(uuid.uuid4())
        self.panels[panel_id] = {
            "id": panel_id,
            "name": "1-son maktab dars tahlili",
            "school": "1-son maktab",
            "code": "7ATAHL",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "T-01/26",
                "title": "Algebra — kvadrat tenglamalar",
                "visitType": "ochiq_dars",
                "lessonDate": "2026-03-12",
                "teacher": "J. Aliyev",
                "observer": "Zam. direktor N. Qodirova",
                "subject": "Matematika",
                "className": "9-A",
                "score": 88,
                "status": "tasdiqlangan",
                "contact": "+998901110011",
                "note": "Faol ishtirok va aniq tushuntirish. Differensiyalash yaxshi.",
                "action": "Uy vazifasini qisqartirish tavsiya etildi.",
            },
            {
                "number": "T-02/26",
                "title": "Ona tili — matn tahlili",
                "visitType": "ozaro_tashrif",
                "lessonDate": "2026-03-18",
                "teacher": "M. Yusupova",
                "observer": "O‘qituvchi D. Rahimova",
                "subject": "Ona tili",
                "className": "7-B",
                "score": 76,
                "status": "baholangan",
                "contact": "+998907770022",
                "note": "Savol-javob usuli samarali; vaqt boshqaruvi o‘rtacha.",
                "action": "Guruh ishini ko‘paytirish.",
            },
            {
                "number": "T-03/26",
                "title": "Fizika — elektr zanjiri",
                "visitType": "nazorat",
                "lessonDate": "2026-03-20",
                "teacher": "A. Karimov",
                "observer": "Fan rahbari",
                "subject": "Fizika",
                "className": "8-A",
                "score": 65,
                "status": "muhokamada",
                "contact": "+998933330033",
                "note": "Laboratoriya xavfsizligi bo‘yicha eslatma kerak.",
                "action": "",
            },
            {
                "number": "T-04/26",
                "title": "Tarix — Buyuk ipak yo‘li",
                "visitType": "attestat",
                "lessonDate": "2026-03-05",
                "teacher": "S. Ergasheva",
                "observer": "Direktor",
                "subject": "Tarix",
                "className": "10-A",
                "score": 92,
                "status": "yopilgan",
                "contact": "ofis@maktab.uz",
                "note": "Yuqori sifatli vizual materiallar va munozara.",
                "action": "Barcha tavsiyalar bajarildi.",
            },
            {
                "number": "T-05/26",
                "title": "Ingliz tili — listening",
                "visitType": "demo",
                "lessonDate": "2026-03-22",
                "teacher": "L. Ahmedova",
                "observer": "Metodist",
                "subject": "Ingliz tili",
                "className": "6-V",
                "score": 0,
                "status": "loyiha",
                "contact": "+998944440044",
                "note": "Loyiha — demo dars rejasini tayyorlash.",
                "action": "",
            },
            {
                "number": "T-06/26",
                "title": "Kimyo — eski kuzatuv",
                "visitType": "mentorlik",
                "lessonDate": "2025-06-10",
                "teacher": "Yangi o‘qituvchi",
                "observer": "Mentor",
                "subject": "Kimyo",
                "className": "9-B",
                "score": 70,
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
                "visitType": item["visitType"],
                "lessonDate": item["lessonDate"],
                "teacher": item["teacher"],
                "observer": item["observer"],
                "subject": item["subject"],
                "className": item["className"],
                "score": item["score"],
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
            "baholangan": 1,
            "muhokamada": 2,
            "tasdiqlangan": 3,
            "yopilgan": 4,
            "arxiv": 5,
        }
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                r["lessonDate"],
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
        visit_type = entry.get("visitType") or "boshqa"
        status = entry.get("status") or "loyiha"
        score = int(entry.get("score") or 0)
        base = {
            **entry,
            "visitTypeLabel": VISIT_TYPE_LABELS.get(visit_type, visit_type),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isDraft": status == "loyiha",
            "isScored": status == "baholangan",
            "isDiscussing": status == "muhokamada",
            "isApproved": status == "tasdiqlangan",
            "isClosed": status == "yopilgan",
            "isArchived": status == "arxiv",
            "isOpen": status in ("loyiha", "baholangan", "muhokamada", "tasdiqlangan"),
            "hasScore": score > 0,
            "hasAction": bool((entry.get("action") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def add_entry_public(
        self,
        code: str,
        title: str,
        visit_type: str = "ochiq_dars",
        lesson_date: str = "",
        teacher: str = "",
        observer: str = "",
        subject: str = "",
        class_name: str = "",
        score: float | int | str = 0,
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
        clean_type = visit_type.strip().lower()
        clean_date = _norm_date(lesson_date)
        clean_teacher = teacher.strip()
        clean_observer = observer.strip()
        clean_subject = subject.strip()
        clean_class = class_name.strip()
        clean_score = _parse_score(score)
        clean_contact = contact.strip()
        clean_note = note.strip()

        if len(clean_title) < 3:
            raise ValueError("Dars mavzusi kerak")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_type not in VISIT_TYPES:
            raise ValueError(
                "Tur: ochiq_dars / ozaro_tashrif / nazorat / "
                "attestat / demo / mentorlik / boshqa"
            )
        if len(clean_teacher) < 2:
            raise ValueError("O‘qituvchi kerak")
        if len(clean_teacher) > 80:
            raise ValueError("O‘qituvchi 80 belgidan oshmasin")
        if len(clean_observer) < 2:
            raise ValueError("Kuzatuvchi kerak")
        if len(clean_observer) > 80:
            raise ValueError("Kuzatuvchi 80 belgidan oshmasin")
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
                raise ValueError("Shu tahlil raqami allaqachon bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "panelId": panel["id"],
            "number": clean_number,
            "title": clean_title,
            "visitType": clean_type,
            "lessonDate": clean_date,
            "teacher": clean_teacher,
            "observer": clean_observer,
            "subject": clean_subject,
            "className": clean_class,
            "score": clean_score,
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
        visit_type: str = "ochiq_dars",
        lesson_date: str = "",
        teacher: str = "",
        observer: str = "",
        subject: str = "",
        class_name: str = "",
        score: float | int | str = 0,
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
            visit_type,
            lesson_date,
            teacher,
            observer,
            subject,
            class_name,
            score,
            contact,
            note,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: loyiha / baholangan / muhokamada / tasdiqlangan / yopilgan / arxiv"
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
        score: float | int | str | None = None,
    ) -> dict[str, Any]:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Tahlil topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: loyiha / baholangan / muhokamada / tasdiqlangan / yopilgan / arxiv"
            )
        entry["status"] = clean_status
        if action is not None:
            clean_action = action.strip()
            if len(clean_action) > 600:
                raise ValueError("Tavsiya matni 600 belgidan oshmasin")
            entry["action"] = clean_action
        if score is not None:
            entry["score"] = _parse_score(score)
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Tahlil topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.entries[entry_id]

    def _type_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in VISIT_TYPES}
        for entry in entries:
            counts[entry["visitType"]] = counts.get(entry["visitType"], 0) + 1
        return counts

    def _status_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for entry in entries:
            counts[entry["status"]] = counts.get(entry["status"], 0) + 1
        return counts

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, Any]:
        scored = [int(r.get("score") or 0) for r in entries if int(r.get("score") or 0) > 0]
        avg = round(sum(scored) / len(scored), 1) if scored else 0
        return {
            "analysesCount": len(entries),
            "draftCount": sum(1 for r in entries if r["status"] == "loyiha"),
            "scoredCount": sum(1 for r in entries if r["status"] == "baholangan"),
            "discussingCount": sum(1 for r in entries if r["status"] == "muhokamada"),
            "approvedCount": sum(1 for r in entries if r["status"] == "tasdiqlangan"),
            "closedCount": sum(1 for r in entries if r["status"] == "yopilgan"),
            "archivedCount": sum(1 for r in entries if r["status"] == "arxiv"),
            "averageScore": avg,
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
            "visitTypes": VISIT_TYPES,
            "visitTypeLabels": VISIT_TYPE_LABELS,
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
            "visitTypes": VISIT_TYPES,
            "visitTypeLabels": VISIT_TYPE_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
