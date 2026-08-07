"""In-memory store for ISHLANMA — dars ishlanmalari paneli."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


SUBJECTS = [
    "matematika",
    "ona_tili",
    "ingliz",
    "fizika",
    "kimyo",
    "biologiya",
    "tarix",
    "informatika",
    "boshqa",
]

SUBJECT_LABELS = {
    "matematika": "Matematika",
    "ona_tili": "Ona tili",
    "ingliz": "Ingliz tili",
    "fizika": "Fizika",
    "kimyo": "Kimyo",
    "biologiya": "Biologiya",
    "tarix": "Tarix",
    "informatika": "Informatika",
    "boshqa": "Boshqa fan",
}

KINDS = [
    "kirish",
    "asosiy",
    "mustahkamlash",
    "baholash",
    "uy_vazifa",
    "integratsiya",
    "boshqa",
]

KIND_LABELS = {
    "kirish": "Kirish qismi",
    "asosiy": "Asosiy qism",
    "mustahkamlash": "Mustahkamlash",
    "baholash": "Baholash",
    "uy_vazifa": "Uy vazifa",
    "integratsiya": "Integratsiya",
    "boshqa": "Boshqa",
}

METHODS = [
    "suhbat",
    "amaliyot",
    "guruh",
    "loyiha",
    "tadqiqot",
    "oyin",
    "boshqa",
]

METHOD_LABELS = {
    "suhbat": "Suhbat",
    "amaliyot": "Amaliyot",
    "guruh": "Guruh ishi",
    "loyiha": "Loyiha",
    "tadqiqot": "Tadqiqot",
    "oyin": "O‘yin",
    "boshqa": "Boshqa metod",
}

STATUSES = [
    "loyiha",
    "tekshiruvda",
    "tasdiqlangan",
    "otkazildi",
    "yopiq",
    "arxiv",
]

STATUS_LABELS = {
    "loyiha": "Loyiha",
    "tekshiruvda": "Tekshiruvda",
    "tasdiqlangan": "Tasdiqlangan",
    "otkazildi": "O‘tkazildi",
    "yopiq": "Yopiq",
    "arxiv": "Arxiv",
}

DURATION_MIN = 5
DURATION_MAX = 90


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _norm_number(value: str) -> str:
    clean = (value or "").strip()
    if len(clean) < 1:
        raise ValueError("Ishlanma raqami kerak")
    if len(clean) > 40:
        raise ValueError("Ishlanma raqami 40 belgidan oshmasin")
    return clean


def _next_entry_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"I-{seq:02d}/26"


def _parse_duration(duration: int | str | None) -> int:
    if duration is None or duration == "":
        raise ValueError("Davomiylik (daqiqa) kerak")
    try:
        value = int(duration)
    except (TypeError, ValueError) as exc:
        raise ValueError("Davomiylik butun son (daqiqa)") from exc
    if value < DURATION_MIN or value > DURATION_MAX:
        raise ValueError(f"Davomiylik {DURATION_MIN}–{DURATION_MAX} daqiqa")
    return value


class Store:
    def __init__(self) -> None:
        self.teachers: dict[str, dict[str, Any]] = {}
        self.panels: dict[str, dict[str, Any]] = {}
        self.entries: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> teacher_id
        self._seed()

    def _seed(self) -> None:
        tid = str(uuid.uuid4())
        self.teachers[tid] = {
            "id": tid,
            "name": "Dilnoza Karimova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        panel_id = str(uuid.uuid4())
        self.panels[panel_id] = {
            "id": panel_id,
            "name": "7-A dars ishlanmalari",
            "school": "1-son maktab",
            "code": "7AISHL",
            "className": "7-A",
            "term": "2025–2026",
            "status": "ochiq",
            "teacherId": tid,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "I-01/26",
                "title": "Kvadrat tenglamalar — kirish",
                "kind": "kirish",
                "method": "suhbat",
                "subject": "matematika",
                "date": "2026-03-10",
                "className": "7-A",
                "teacher": "Dilnoza Karimova",
                "duration": 10,
                "outcome": "O‘quvchilar mavzu maqsadini tushunadi",
                "status": "tasdiqlangan",
                "contact": "+998901110011",
                "notes": "Motivatsion savol va kunlik maqsad yoziladi.",
            },
            {
                "number": "I-02/26",
                "title": "Diskriminant formulasi",
                "kind": "asosiy",
                "method": "amaliyot",
                "subject": "matematika",
                "date": "2026-03-10",
                "className": "7-A",
                "teacher": "Dilnoza Karimova",
                "duration": 25,
                "outcome": "Formula mustaqil qo‘llanadi",
                "status": "tekshiruvda",
                "contact": "malika@maternal.uz",
                "notes": "Doskada 2 misol, daftarada 3 misol.",
            },
            {
                "number": "I-03/26",
                "title": "Present Perfect — dialog",
                "kind": "mustahkamlash",
                "method": "guruh",
                "subject": "ingliz",
                "date": "2026-03-11",
                "className": "7-A",
                "teacher": "Sevara Aliyeva",
                "duration": 15,
                "outcome": "Juftlikda dialog tuziladi",
                "status": "loyiha",
                "contact": "+998907770022",
                "notes": "3 guruh: sayohat, maktab, oila mavzulari.",
            },
            {
                "number": "I-04/26",
                "title": "Matn tahlili — uy vazifa",
                "kind": "uy_vazifa",
                "method": "loyiha",
                "subject": "ona_tili",
                "date": "2026-03-09",
                "className": "7-A",
                "teacher": "Nodira Saidova",
                "duration": 20,
                "outcome": "Qisqa tahlil yozuvi topshiriladi",
                "status": "loyiha",
                "contact": "nodira@maktab.uz",
                "notes": "1 betlik tahlil; mezonlar beriladi.",
            },
            {
                "number": "I-05/26",
                "title": "Mexanik energiyani o‘lchash",
                "kind": "baholash",
                "method": "tadqiqot",
                "subject": "fizika",
                "date": "2026-02-28",
                "className": "7-A",
                "teacher": "Olim Hasanov",
                "duration": 40,
                "outcome": "Laboratoriya hisoboti baholanadi",
                "status": "otkazildi",
                "contact": "+998933330033",
                "notes": "Jadvallar va xulosa majburiy.",
            },
            {
                "number": "I-06/26",
                "title": "Kimyo o‘yini — arxiv",
                "kind": "integratsiya",
                "method": "oyin",
                "subject": "kimyo",
                "date": "2025-12-15",
                "className": "7-A",
                "teacher": "Dilnoza Karimova",
                "duration": 30,
                "outcome": "Elementlar eslab qolinadi",
                "status": "arxiv",
                "contact": "+998944440044",
                "notes": "O‘tgan yarim yillik ishlanma.",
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
                "kind": item["kind"],
                "method": item["method"],
                "subject": item["subject"],
                "date": item["date"],
                "className": item["className"],
                "teacher": item["teacher"],
                "duration": item["duration"],
                "outcome": item["outcome"],
                "status": item["status"],
                "contact": item["contact"],
                "notes": item["notes"],
                "createdAt": now,
                "updatedAt": now,
            }

    def register_teacher(self, name: str, phone: str) -> dict[str, Any]:
        clean_name = name.strip()
        clean_phone = phone.strip()
        if len(clean_name) < 2:
            raise ValueError("Ism juda qisqa")
        tid = str(uuid.uuid4())
        self.teachers[tid] = {
            "id": tid,
            "name": clean_name,
            "phone": clean_phone,
            "createdAt": _now().isoformat(),
        }
        token = secrets.token_urlsafe(24)
        self.tokens[token] = tid
        return {"token": token, "teacher": self.teachers[tid]}

    def teacher_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        tid = self.tokens.get(token)
        if not tid:
            return None
        return self.teachers.get(tid)

    def create_panel(
        self,
        teacher: dict[str, Any],
        name: str,
        school: str,
        class_name: str = "",
        term: str = "",
    ) -> dict[str, Any]:
        clean_name = name.strip()
        clean_school = school.strip()
        clean_class = (class_name or "").strip()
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
            "className": clean_class,
            "term": clean_term,
            "status": "ochiq",
            "teacherId": teacher["id"],
            "createdAt": _now().isoformat(),
        }
        self.panels[pid] = row
        return self._enrich_panel(row)

    def panels_for_teacher(self, teacher_id: str) -> list[dict[str, Any]]:
        return [p for p in self.panels.values() if p["teacherId"] == teacher_id]

    def panel_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.panels.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_entries(self, panel_id: str) -> list[dict[str, Any]]:
        rows = [e for e in self.entries.values() if e["panelId"] == panel_id]
        status_rank = {
            "loyiha": 0,
            "tekshiruvda": 1,
            "tasdiqlangan": 2,
            "otkazildi": 3,
            "yopiq": 4,
            "arxiv": 5,
        }
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                r.get("date") or "",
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
        subject = entry.get("subject") or "boshqa"
        kind = entry.get("kind") or "boshqa"
        method = entry.get("method") or "boshqa"
        status = entry.get("status") or "loyiha"
        duration = int(entry.get("duration") or 0)
        base = {
            **entry,
            "subjectLabel": SUBJECT_LABELS.get(subject, subject),
            "kindLabel": KIND_LABELS.get(kind, kind),
            "methodLabel": METHOD_LABELS.get(method, method),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isDraft": status == "loyiha",
            "isReviewing": status == "tekshiruvda",
            "isApproved": status == "tasdiqlangan",
            "isDelivered": status == "otkazildi",
            "isClosed": status == "yopiq",
            "isArchived": status == "arxiv",
            "isOpen": status in ("loyiha", "tekshiruvda"),
            "durationLabel": f"{duration} daqiqa",
            "isLong": duration >= 40,
            "isShort": duration <= 15,
        }
        if public:
            base.pop("contact", None)
        return base

    def _validate_entry_fields(
        self,
        title: str,
        kind: str,
        method: str,
        subject: str,
        date: str,
        class_name: str,
        teacher: str,
        duration: int | str | None,
        outcome: str,
        contact: str,
        notes: str,
    ) -> dict[str, Any]:
        clean_title = title.strip()
        clean_kind = kind.strip().lower()
        clean_method = method.strip().lower()
        clean_subject = subject.strip().lower()
        clean_date = (date or "").strip()
        clean_class = class_name.strip()
        clean_teacher = teacher.strip()
        clean_duration = _parse_duration(duration)
        clean_outcome = outcome.strip()
        clean_contact = contact.strip()
        clean_notes = notes.strip()

        if len(clean_title) < 2:
            raise ValueError("Mavzu juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Ishlanma turi: kirish / asosiy / mustahkamlash / baholash / "
                "uy_vazifa / integratsiya / boshqa"
            )
        if clean_method not in METHODS:
            raise ValueError(
                "Metod: suhbat / amaliyot / guruh / loyiha / "
                "tadqiqot / oyin / boshqa"
            )
        if clean_subject not in SUBJECTS:
            raise ValueError(
                "Fan: matematika / ona_tili / ingliz / fizika / kimyo / "
                "biologiya / tarix / informatika / boshqa"
            )
        if clean_date and len(clean_date) > 40:
            raise ValueError("Sana 40 belgidan oshmasin")
        if len(clean_class) < 1:
            raise ValueError("Sinf kerak")
        if len(clean_class) > 40:
            raise ValueError("Sinf 40 belgidan oshmasin")
        if len(clean_teacher) < 2:
            raise ValueError("O‘qituvchi ismi kerak")
        if len(clean_teacher) > 80:
            raise ValueError("O‘qituvchi ismi 80 belgidan oshmasin")
        if len(clean_outcome) < 5:
            raise ValueError("Kutilgan natija kamida 5 belgi")
        if len(clean_outcome) > 200:
            raise ValueError("Kutilgan natija 200 belgidan oshmasin")
        if len(clean_contact) < 5:
            raise ValueError("Aloqa (telefon yoki email) kerak")
        if len(clean_contact) > 80:
            raise ValueError("Aloqa 80 belgidan oshmasin")
        if len(clean_notes) < 5:
            raise ValueError("Izoh kamida 5 belgi")
        if len(clean_notes) > 800:
            raise ValueError("Izoh 800 belgidan oshmasin")

        return {
            "title": clean_title,
            "kind": clean_kind,
            "method": clean_method,
            "subject": clean_subject,
            "date": clean_date,
            "className": clean_class,
            "teacher": clean_teacher,
            "duration": clean_duration,
            "outcome": clean_outcome,
            "contact": clean_contact,
            "notes": clean_notes,
        }

    def add_entry_public(
        self,
        code: str,
        title: str,
        kind: str = "boshqa",
        method: str = "boshqa",
        subject: str = "boshqa",
        date: str = "",
        class_name: str = "",
        teacher: str = "",
        duration: int | str | None = 15,
        outcome: str = "",
        contact: str = "",
        notes: str = "",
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
        fields = self._validate_entry_fields(
            title,
            kind,
            method,
            subject,
            date,
            class_name,
            teacher,
            duration,
            outcome,
            contact,
            notes,
        )

        for existing_row in self.entries.values():
            if (
                existing_row["panelId"] == panel["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu ishlanma raqami allaqachon bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "panelId": panel["id"],
            "number": clean_number,
            **fields,
            "status": "loyiha",
            "createdAt": now,
            "updatedAt": now,
        }
        self.entries[eid] = row
        return self._enrich_entry(row, public=True)

    def add_entry_teacher(
        self,
        teacher: dict[str, Any],
        panel_id: str,
        title: str,
        kind: str = "boshqa",
        method: str = "boshqa",
        subject: str = "boshqa",
        date: str = "",
        class_name: str = "",
        teacher_name: str = "",
        duration: int | str | None = 15,
        outcome: str = "",
        contact: str = "",
        notes: str = "",
        number: str = "",
        status: str = "loyiha",
    ) -> dict[str, Any]:
        panel = self.panels.get(panel_id)
        if not panel or panel["teacherId"] != teacher["id"]:
            raise ValueError("Panel topilmadi yoki ruxsat yo‘q")

        result = self.add_entry_public(
            panel["code"],
            title,
            kind,
            method,
            subject,
            date,
            class_name,
            teacher_name,
            duration,
            outcome,
            contact,
            notes,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: loyiha / tekshiruvda / tasdiqlangan / "
                "otkazildi / yopiq / arxiv"
            )
        entry = self.entries[result["id"]]
        entry["status"] = clean_status
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def set_entry_status(
        self,
        teacher: dict[str, Any],
        entry_id: str,
        status: str,
        duration: int | str | None = None,
        notes: str | None = None,
        outcome: str | None = None,
    ) -> dict[str, Any]:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Ishlanma topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: loyiha / tekshiruvda / tasdiqlangan / "
                "otkazildi / yopiq / arxiv"
            )
        entry["status"] = clean_status
        if duration is not None:
            entry["duration"] = _parse_duration(duration)
        if notes is not None:
            clean_notes = notes.strip()
            if len(clean_notes) > 800:
                raise ValueError("Izoh 800 belgidan oshmasin")
            if len(clean_notes) < 5:
                raise ValueError("Izoh kamida 5 belgi")
            entry["notes"] = clean_notes
        if outcome is not None:
            clean_outcome = outcome.strip()
            if len(clean_outcome) > 200:
                raise ValueError("Kutilgan natija 200 belgidan oshmasin")
            if len(clean_outcome) < 5:
                raise ValueError("Kutilgan natija kamida 5 belgi")
            entry["outcome"] = clean_outcome
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, teacher: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Ishlanma topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.entries[entry_id]

    def _subject_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in SUBJECTS}
        for item in entries:
            counts[item["subject"]] = counts.get(item["subject"], 0) + 1
        return counts

    def _kind_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {k: 0 for k in KINDS}
        for item in entries:
            counts[item["kind"]] = counts.get(item["kind"], 0) + 1
        return counts

    def _method_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {m: 0 for m in METHODS}
        for item in entries:
            counts[item["method"]] = counts.get(item["method"], 0) + 1
        return counts

    def _status_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for item in entries:
            counts[item["status"]] = counts.get(item["status"], 0) + 1
        return counts

    def _duration_stats(self, entries: list[dict[str, Any]]) -> dict[str, Any]:
        durations = [int(e["duration"]) for e in entries if e.get("duration") is not None]
        total = sum(durations) if durations else 0
        average = round(total / len(durations), 1) if durations else None
        return {"durationTotal": total, "averageDuration": average}

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "plansCount": len(entries),
            "draftCount": sum(1 for e in entries if e["status"] == "loyiha"),
            "reviewingCount": sum(1 for e in entries if e["status"] == "tekshiruvda"),
            "approvedCount": sum(1 for e in entries if e["status"] == "tasdiqlangan"),
            "deliveredCount": sum(1 for e in entries if e["status"] == "otkazildi"),
            "closedCount": sum(1 for e in entries if e["status"] == "yopiq"),
            "archivedCount": sum(1 for e in entries if e["status"] == "arxiv"),
            "longCount": sum(1 for e in entries if int(e.get("duration") or 0) >= 40),
            "shortCount": sum(1 for e in entries if int(e.get("duration") or 0) <= 15),
            **self._duration_stats(entries),
        }

    def public_panel_view(self, code: str) -> dict[str, Any] | None:
        panel = self.panel_by_code(code)
        if not panel:
            return None
        person = self.teachers.get(panel.get("teacherId", ""), {})
        raw = [
            e
            for e in self._sorted_entries(panel["id"])
            if e["status"] != "arxiv"
        ]
        entries = [self._enrich_entry(e, public=True) for e in raw]
        enriched = self._enrich_panel(panel)
        return {
            "panel": {
                "id": enriched["id"],
                "name": enriched["name"],
                "school": enriched["school"],
                "code": enriched["code"],
                "className": enriched["className"],
                "term": enriched["term"],
                "status": enriched["status"],
                "statusLabel": enriched["statusLabel"],
                "teacherName": person.get("name", ""),
            },
            "entries": entries,
            **self._counts(entries),
            "subjects": SUBJECTS,
            "subjectLabels": SUBJECT_LABELS,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "methods": METHODS,
            "methodLabels": METHOD_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "durationMin": DURATION_MIN,
            "durationMax": DURATION_MAX,
            "subjectCounts": self._subject_counts(entries),
            "kindCounts": self._kind_counts(entries),
            "methodCounts": self._method_counts(entries),
            "statusCounts": self._status_counts(entries),
        }

    def teacher_panels(self, teacher: dict[str, Any]) -> dict[str, Any]:
        panels = self.panels_for_teacher(teacher["id"])
        payload = []
        for panel in panels:
            entries = [
                self._enrich_entry(e) for e in self._sorted_entries(panel["id"])
            ]
            enriched = self._enrich_panel(panel)
            payload.append(
                {
                    **enriched,
                    "entries": entries,
                    **self._counts(entries),
                    "subjectCounts": self._subject_counts(entries),
                    "kindCounts": self._kind_counts(entries),
                    "methodCounts": self._method_counts(entries),
                    "statusCounts": self._status_counts(entries),
                }
            )
        return {
            "teacher": teacher,
            "panels": payload,
            "subjects": SUBJECTS,
            "subjectLabels": SUBJECT_LABELS,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "methods": METHODS,
            "methodLabels": METHOD_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "durationMin": DURATION_MIN,
            "durationMax": DURATION_MAX,
        }


store = Store()
