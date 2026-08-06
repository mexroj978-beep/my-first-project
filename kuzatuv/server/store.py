"""In-memory store for KUZATUV — dars kuzatuvi paneli."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


KINDS = [
    "ochiq_dars",
    "oddiy",
    "integratsiya",
    "nazorat",
    "mentorlik",
    "boshqa",
]

KIND_LABELS = {
    "ochiq_dars": "Ochiq dars",
    "oddiy": "Oddiy kuzatuv",
    "integratsiya": "Integratsiya",
    "nazorat": "Nazorat darsi",
    "mentorlik": "Mentorlik",
    "boshqa": "Boshqa",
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

PRIORITIES = ["past", "oddiy", "yuqori"]

PRIORITY_LABELS = {
    "past": "Past",
    "oddiy": "Oddiy",
    "yuqori": "Yuqori",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _norm_number(value: str) -> str:
    clean = (value or "").strip()
    if len(clean) < 1:
        raise ValueError("Kuzatuv raqami kerak")
    if len(clean) > 40:
        raise ValueError("Kuzatuv raqami 40 belgidan oshmasin")
    return clean


def _next_entry_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"K-{seq:02d}/26"


def _parse_score(score: int | str | None) -> int | None:
    if score is None or score == "":
        return None
    try:
        value = int(score)
    except (TypeError, ValueError) as exc:
        raise ValueError("Baho 1 dan 5 gacha butun son") from exc
    if value < 1 or value > 5:
        raise ValueError("Baho 1 dan 5 gacha")
    return value


class Store:
    def __init__(self) -> None:
        self.coordinators: dict[str, dict[str, Any]] = {}
        self.panels: dict[str, dict[str, Any]] = {}
        self.entries: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> coordinator_id
        self._seed()

    def _seed(self) -> None:
        cid = str(uuid.uuid4())
        self.coordinators[cid] = {
            "id": cid,
            "name": "Dilshoda Karimova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        panel_id = str(uuid.uuid4())
        self.panels[panel_id] = {
            "id": panel_id,
            "name": "1-son maktab dars kuzatuvi",
            "school": "1-son maktab",
            "code": "7AKUZV",
            "term": "2025–2026",
            "status": "ochiq",
            "coordinatorId": cid,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "K-01/26",
                "title": "Matematika — foizlar mavzusi",
                "kind": "ochiq_dars",
                "date": "2026-03-12",
                "teacher": "Gulnora Axmedova",
                "subject": "Matematika",
                "className": "7-A",
                "observer": "Dilshoda Karimova",
                "score": None,
                "priority": "yuqori",
                "status": "rejalashtirilgan",
                "contact": "+998901110011",
                "notes": "Ochiq dars — ota-onalar va metodistlar taklif etilgan.",
                "conclusion": "",
            },
            {
                "number": "K-02/26",
                "title": "Ona tili — insho yozish",
                "kind": "oddiy",
                "date": "2026-03-05",
                "teacher": "Malika Toshmatova",
                "subject": "Ona tili",
                "className": "8-B",
                "observer": "Dilshoda Karimova",
                "score": 4,
                "priority": "oddiy",
                "status": "baholangan",
                "contact": "+998907770022",
                "notes": "O‘quvchilar faol ishtirok etdi; differensiatsiya yaxshi.",
                "conclusion": "Keyingi darsda mustaqil ish vaqtini 5 daqiqa uzaytirish.",
            },
            {
                "number": "K-03/26",
                "title": "Tarix + adabiyot integratsiyasi",
                "kind": "integratsiya",
                "date": "2026-03-18",
                "teacher": "Sardor Rahimov / Nilufar",
                "subject": "Tarix / Adabiyot",
                "className": "9-A",
                "observer": "Zafar Qodirov",
                "score": None,
                "priority": "oddiy",
                "status": "yangi",
                "contact": "zafar@maktab.uz",
                "notes": "Ikki fan birgalikda — dars rejasi kelishilishi kerak.",
                "conclusion": "",
            },
            {
                "number": "K-04/26",
                "title": "Fizika laboratoriya — elektr zanjiri",
                "kind": "nazorat",
                "date": "2026-02-28",
                "teacher": "Jasur Aliyev",
                "subject": "Fizika",
                "className": "10-A",
                "observer": "Dilshoda Karimova",
                "score": 5,
                "priority": "yuqori",
                "status": "yopilgan",
                "contact": "+998933330033",
                "notes": "Xavfsizlik qoidalari to‘liq rioya qilindi.",
                "conclusion": "Namuna dars sifatida yosh o‘qituvchilarga tavsiya.",
            },
            {
                "number": "K-05/26",
                "title": "Yosh o‘qituvchi — ingliz tili",
                "kind": "mentorlik",
                "date": "2026-03-08",
                "teacher": "Sevara Yusupova",
                "subject": "Ingliz tili",
                "className": "5-V",
                "observer": "Mentor — Madina",
                "score": 3,
                "priority": "oddiy",
                "status": "otkazilgan",
                "contact": "madina@maktab.uz",
                "notes": "Motivatsiya yaxshi; vaqtni boshqarishni yaxshilash kerak.",
                "conclusion": "",
            },
            {
                "number": "K-06/26",
                "title": "Jismoniy tarbiya — o‘yinlar",
                "kind": "boshqa",
                "date": "2025-12-10",
                "teacher": "Bobur Saidov",
                "subject": "Jismoniy tarbiya",
                "className": "6-A",
                "observer": "Dilshoda Karimova",
                "score": 4,
                "priority": "past",
                "status": "arxiv",
                "contact": "+998944440044",
                "notes": "Qishki mavsum — ichki zal.",
                "conclusion": "Arxiv — chorak yakuni.",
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
                "date": item["date"],
                "teacher": item["teacher"],
                "subject": item["subject"],
                "className": item["className"],
                "observer": item["observer"],
                "score": item["score"],
                "priority": item["priority"],
                "status": item["status"],
                "contact": item["contact"],
                "notes": item["notes"],
                "conclusion": item["conclusion"],
                "createdAt": now,
                "updatedAt": now,
            }

    def register_coordinator(self, name: str, phone: str) -> dict[str, Any]:
        clean_name = name.strip()
        clean_phone = phone.strip()
        if len(clean_name) < 2:
            raise ValueError("Ism juda qisqa")
        cid = str(uuid.uuid4())
        self.coordinators[cid] = {
            "id": cid,
            "name": clean_name,
            "phone": clean_phone,
            "createdAt": _now().isoformat(),
        }
        token = secrets.token_urlsafe(24)
        self.tokens[token] = cid
        return {"token": token, "coordinator": self.coordinators[cid]}

    def coordinator_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        cid = self.tokens.get(token)
        if not cid:
            return None
        return self.coordinators.get(cid)

    def create_panel(
        self,
        coordinator: dict[str, Any],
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
            "coordinatorId": coordinator["id"],
            "createdAt": _now().isoformat(),
        }
        self.panels[pid] = row
        return self._enrich_panel(row)

    def panels_for_coordinator(self, coordinator_id: str) -> list[dict[str, Any]]:
        return [
            p for p in self.panels.values() if p["coordinatorId"] == coordinator_id
        ]

    def panel_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.panels.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_entries(self, panel_id: str) -> list[dict[str, Any]]:
        rows = [e for e in self.entries.values() if e["panelId"] == panel_id]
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
                priority_rank.get(r["priority"], 9),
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
        kind = entry.get("kind") or "boshqa"
        status = entry.get("status") or "yangi"
        priority = entry.get("priority") or "oddiy"
        score = entry.get("score")
        base = {
            **entry,
            "kindLabel": KIND_LABELS.get(kind, kind),
            "statusLabel": STATUS_LABELS.get(status, status),
            "priorityLabel": PRIORITY_LABELS.get(priority, priority),
            "isNew": status == "yangi",
            "isPlanned": status == "rejalashtirilgan",
            "isHeld": status == "otkazilgan",
            "isScored": status == "baholangan",
            "isClosed": status == "yopilgan",
            "isArchived": status == "arxiv",
            "isOpen": status in ("yangi", "rejalashtirilgan", "otkazilgan"),
            "isHighPriority": priority == "yuqori",
            "hasScore": score is not None,
            "hasConclusion": bool((entry.get("conclusion") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def _validate_entry_fields(
        self,
        title: str,
        kind: str,
        date: str,
        teacher: str,
        subject: str,
        class_name: str,
        observer: str,
        score: int | str | None,
        priority: str,
        contact: str,
        notes: str,
        conclusion: str,
    ) -> dict[str, Any]:
        clean_title = title.strip()
        clean_kind = kind.strip().lower()
        clean_date = (date or "").strip()
        clean_teacher = teacher.strip()
        clean_subject = subject.strip()
        clean_class = class_name.strip()
        clean_observer = observer.strip()
        clean_score = _parse_score(score)
        clean_priority = priority.strip().lower()
        clean_contact = contact.strip()
        clean_notes = notes.strip()
        clean_conclusion = (conclusion or "").strip()

        if len(clean_title) < 2:
            raise ValueError("Mavzu juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: ochiq_dars / oddiy / integratsiya / nazorat / mentorlik / boshqa"
            )
        if clean_date and len(clean_date) > 40:
            raise ValueError("Sana 40 belgidan oshmasin")
        if len(clean_teacher) < 2:
            raise ValueError("O‘qituvchi ismi kerak")
        if len(clean_teacher) > 80:
            raise ValueError("O‘qituvchi ismi 80 belgidan oshmasin")
        if len(clean_subject) < 2:
            raise ValueError("Fan nomi kerak")
        if len(clean_subject) > 60:
            raise ValueError("Fan nomi 60 belgidan oshmasin")
        if len(clean_class) < 1:
            raise ValueError("Sinf kerak")
        if len(clean_class) > 40:
            raise ValueError("Sinf 40 belgidan oshmasin")
        if len(clean_observer) < 2:
            raise ValueError("Kuzatuvchi ismi kerak")
        if len(clean_observer) > 80:
            raise ValueError("Kuzatuvchi ismi 80 belgidan oshmasin")
        if clean_priority not in PRIORITIES:
            raise ValueError("Ustuvorlik: past / oddiy / yuqori")
        if len(clean_contact) < 5:
            raise ValueError("Aloqa (telefon yoki email) kerak")
        if len(clean_contact) > 80:
            raise ValueError("Aloqa 80 belgidan oshmasin")
        if len(clean_notes) < 5:
            raise ValueError("Izoh kamida 5 belgi")
        if len(clean_notes) > 800:
            raise ValueError("Izoh 800 belgidan oshmasin")
        if len(clean_conclusion) > 600:
            raise ValueError("Xulosa 600 belgidan oshmasin")

        return {
            "title": clean_title,
            "kind": clean_kind,
            "date": clean_date,
            "teacher": clean_teacher,
            "subject": clean_subject,
            "className": clean_class,
            "observer": clean_observer,
            "score": clean_score,
            "priority": clean_priority,
            "contact": clean_contact,
            "notes": clean_notes,
            "conclusion": clean_conclusion,
        }

    def add_entry_public(
        self,
        code: str,
        title: str,
        kind: str = "oddiy",
        date: str = "",
        teacher: str = "",
        subject: str = "",
        class_name: str = "",
        observer: str = "",
        score: int | str | None = None,
        priority: str = "oddiy",
        contact: str = "",
        notes: str = "",
        conclusion: str = "",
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
            date,
            teacher,
            subject,
            class_name,
            observer,
            score,
            priority,
            contact,
            notes,
            conclusion,
        )

        for existing_row in self.entries.values():
            if (
                existing_row["panelId"] == panel["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu kuzatuv raqami allaqachon bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "panelId": panel["id"],
            "number": clean_number,
            **fields,
            "status": "yangi",
            "createdAt": now,
            "updatedAt": now,
        }
        self.entries[eid] = row
        return self._enrich_entry(row, public=True)

    def add_entry_coordinator(
        self,
        coordinator: dict[str, Any],
        panel_id: str,
        title: str,
        kind: str = "oddiy",
        date: str = "",
        teacher: str = "",
        subject: str = "",
        class_name: str = "",
        observer: str = "",
        score: int | str | None = None,
        priority: str = "oddiy",
        contact: str = "",
        notes: str = "",
        conclusion: str = "",
        number: str = "",
        status: str = "yangi",
    ) -> dict[str, Any]:
        panel = self.panels.get(panel_id)
        if not panel or panel["coordinatorId"] != coordinator["id"]:
            raise ValueError("Panel topilmadi yoki ruxsat yo‘q")

        result = self.add_entry_public(
            panel["code"],
            title,
            kind,
            date,
            teacher,
            subject,
            class_name,
            observer,
            score,
            priority,
            contact,
            notes,
            conclusion,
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
        coordinator: dict[str, Any],
        entry_id: str,
        status: str,
        priority: str | None = None,
        score: int | str | None = None,
        conclusion: str | None = None,
    ) -> dict[str, Any]:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Kuzatuv topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["coordinatorId"] != coordinator["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / rejalashtirilgan / otkazilgan / "
                "baholangan / yopilgan / arxiv"
            )
        entry["status"] = clean_status
        if priority is not None:
            clean_priority = priority.strip().lower()
            if clean_priority not in PRIORITIES:
                raise ValueError("Ustuvorlik: past / oddiy / yuqori")
            entry["priority"] = clean_priority
        if score is not None:
            entry["score"] = _parse_score(score)
        if conclusion is not None:
            clean_conclusion = conclusion.strip()
            if len(clean_conclusion) > 600:
                raise ValueError("Xulosa 600 belgidan oshmasin")
            entry["conclusion"] = clean_conclusion
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, coordinator: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Kuzatuv topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["coordinatorId"] != coordinator["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.entries[entry_id]

    def _kind_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {k: 0 for k in KINDS}
        for item in entries:
            counts[item["kind"]] = counts.get(item["kind"], 0) + 1
        return counts

    def _status_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for item in entries:
            counts[item["status"]] = counts.get(item["status"], 0) + 1
        return counts

    def _priority_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {p: 0 for p in PRIORITIES}
        for item in entries:
            counts[item["priority"]] = counts.get(item["priority"], 0) + 1
        return counts

    def _average_score(self, entries: list[dict[str, Any]]) -> float | None:
        scored = [int(e["score"]) for e in entries if e.get("score") is not None]
        if not scored:
            return None
        return round(sum(scored) / len(scored), 2)

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "recordsCount": len(entries),
            "newCount": sum(1 for e in entries if e["status"] == "yangi"),
            "plannedCount": sum(
                1 for e in entries if e["status"] == "rejalashtirilgan"
            ),
            "heldCount": sum(1 for e in entries if e["status"] == "otkazilgan"),
            "scoredCount": sum(1 for e in entries if e["status"] == "baholangan"),
            "closedCount": sum(1 for e in entries if e["status"] == "yopilgan"),
            "archivedCount": sum(1 for e in entries if e["status"] == "arxiv"),
            "highPriorityCount": sum(
                1 for e in entries if e["priority"] == "yuqori"
            ),
            "withScoreCount": sum(1 for e in entries if e.get("score") is not None),
            "averageScore": self._average_score(entries),
        }

    def public_panel_view(self, code: str) -> dict[str, Any] | None:
        panel = self.panel_by_code(code)
        if not panel:
            return None
        person = self.coordinators.get(panel.get("coordinatorId", ""), {})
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
                "term": enriched["term"],
                "status": enriched["status"],
                "statusLabel": enriched["statusLabel"],
                "coordinatorName": person.get("name", ""),
            },
            "entries": entries,
            **self._counts(entries),
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "priorities": PRIORITIES,
            "priorityLabels": PRIORITY_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "kindCounts": self._kind_counts(entries),
            "priorityCounts": self._priority_counts(entries),
            "statusCounts": self._status_counts(entries),
        }

    def coordinator_panels(self, coordinator: dict[str, Any]) -> dict[str, Any]:
        panels = self.panels_for_coordinator(coordinator["id"])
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
                    "kindCounts": self._kind_counts(entries),
                    "priorityCounts": self._priority_counts(entries),
                    "statusCounts": self._status_counts(entries),
                }
            )
        return {
            "coordinator": coordinator,
            "panels": payload,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "priorities": PRIORITIES,
            "priorityLabels": PRIORITY_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
