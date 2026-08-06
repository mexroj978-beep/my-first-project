"""In-memory store for OLIMPIADA — maktab olimpiadasi ishtirokchilari."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


SUBJECTS = [
    "matematika",
    "fizika",
    "kimyo",
    "biologiya",
    "informatika",
    "ona_tili",
    "ingliz",
    "tarix",
    "geografiya",
    "boshqa",
]

SUBJECT_LABELS = {
    "matematika": "Matematika",
    "fizika": "Fizika",
    "kimyo": "Kimyo",
    "biologiya": "Biologiya",
    "informatika": "Informatika",
    "ona_tili": "Ona tili",
    "ingliz": "Ingliz tili",
    "tarix": "Tarix",
    "geografiya": "Geografiya",
    "boshqa": "Boshqa",
}

LEVELS = [
    "maktab",
    "tuman",
    "viloyat",
    "respublika",
]

LEVEL_LABELS = {
    "maktab": "Maktab",
    "tuman": "Tuman",
    "viloyat": "Viloyat",
    "respublika": "Respublika",
}

STATUSES = [
    "ariza",
    "qabul",
    "tayyorlov",
    "ishtirok",
    "golib",
    "arxiv",
]

STATUS_LABELS = {
    "ariza": "Ariza",
    "qabul": "Qabul",
    "tayyorlov": "Tayyorlov",
    "ishtirok": "Ishtirok",
    "golib": "G‘olib",
    "arxiv": "Arxiv",
}

HIGH_SCORE = 85.0


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _norm_number(value: str) -> str:
    clean = (value or "").strip()
    if len(clean) < 1:
        raise ValueError("Ishtirok raqami kerak")
    if len(clean) > 40:
        raise ValueError("Ishtirok raqami 40 belgidan oshmasin")
    return clean


def _next_entry_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"O-{seq:02d}/26"


def _parse_score(value: float | int | str) -> float:
    try:
        score = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("Ball: raqam kerak") from exc
    if score < 0 or score > 100:
        raise ValueError("Ball: 0–100 oralig‘ida")
    return round(score, 1)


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
            "name": "Dilnoza Rahimova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        panel_id = str(uuid.uuid4())
        self.panels[panel_id] = {
            "id": panel_id,
            "name": "1-son maktab olimpiada paneli",
            "school": "1-son maktab",
            "code": "7AOLMP",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "O-01/26",
                "studentName": "Aziza Karimova",
                "subject": "matematika",
                "className": "9-A",
                "level": "tuman",
                "score": 92.0,
                "status": "golib",
                "contact": "+998901110011",
                "note": "Tuman bosqichida 1-o‘rin — viloyatga tavsiya.",
                "action": "Viloyat ro‘yxatiga kiritildi.",
            },
            {
                "number": "O-02/26",
                "studentName": "Jasur Aliyev",
                "subject": "informatika",
                "className": "10-B",
                "level": "maktab",
                "score": 78.0,
                "status": "ishtirok",
                "contact": "+998907770022",
                "note": "Maktab bosqichi — dasturlash bo‘yicha.",
                "action": "Kabinet 12 da tayyorlov.",
            },
            {
                "number": "O-03/26",
                "studentName": "Nilufar Saidova",
                "subject": "kimyo",
                "className": "11-A",
                "level": "viloyat",
                "score": 88.0,
                "status": "tayyorlov",
                "contact": "+998933330033",
                "note": "Viloyat finaliga chiqdi — laboratoriya mashqlari.",
                "action": "",
            },
            {
                "number": "O-04/26",
                "studentName": "Olim Hasanov",
                "subject": "fizika",
                "className": "8-A",
                "level": "maktab",
                "score": 65.0,
                "status": "qabul",
                "contact": "olim@maktab.uz",
                "note": "Ariza qabul qilindi — birinchi mashg‘ulot.",
                "action": "Mentor: Fizika o‘qituvchisi.",
            },
            {
                "number": "O-05/26",
                "studentName": "Madina Yusupova",
                "subject": "biologiya",
                "className": "7-B",
                "level": "maktab",
                "score": 0.0,
                "status": "ariza",
                "contact": "+998944440044",
                "note": "Yangi ariza — maktab bosqichiga.",
                "action": "",
            },
            {
                "number": "O-06/26",
                "studentName": "Nodira",
                "subject": "tarix",
                "className": "11-B",
                "level": "tuman",
                "score": 54.0,
                "status": "arxiv",
                "contact": "nodira@maktab.uz",
                "note": "O‘tgan yilgi ariza — arxiv.",
                "action": "Yangi o‘quv yiliga ko‘chirilmadi.",
            },
        ]
        for item in samples:
            eid = str(uuid.uuid4())
            now = _now().isoformat()
            self.entries[eid] = {
                "id": eid,
                "panelId": panel_id,
                "number": item["number"],
                "studentName": item["studentName"],
                "subject": item["subject"],
                "className": item["className"],
                "level": item["level"],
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
            "ariza": 0,
            "qabul": 1,
            "tayyorlov": 2,
            "ishtirok": 3,
            "golib": 4,
            "arxiv": 5,
        }
        level_rank = {level: i for i, level in enumerate(LEVELS)}
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                -level_rank.get(r["level"], 0),
                -float(r["score"]),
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
        status = entry.get("status") or "ariza"
        level = entry.get("level") or "maktab"
        score = float(entry.get("score") or 0)
        base = {
            **entry,
            "subjectLabel": SUBJECT_LABELS.get(subject, subject),
            "statusLabel": STATUS_LABELS.get(status, status),
            "levelLabel": LEVEL_LABELS.get(level, level),
            "isApplication": status == "ariza",
            "isAccepted": status == "qabul",
            "isPrep": status == "tayyorlov",
            "isCompeting": status == "ishtirok",
            "isWinner": status == "golib",
            "isArchived": status == "arxiv",
            "isOpen": status in ("ariza", "qabul", "tayyorlov", "ishtirok"),
            "isHighScore": score >= HIGH_SCORE,
            "hasAction": bool((entry.get("action") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def add_entry_public(
        self,
        code: str,
        student_name: str,
        subject: str = "matematika",
        class_name: str = "",
        level: str = "maktab",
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
        clean_student = student_name.strip()
        clean_subject = subject.strip().lower()
        clean_class = class_name.strip()
        clean_level = level.strip().lower()
        clean_score = _parse_score(score)
        clean_contact = contact.strip()
        clean_note = note.strip()

        if len(clean_student) < 2:
            raise ValueError("O‘quvchi ismi kerak")
        if len(clean_student) > 80:
            raise ValueError("O‘quvchi ismi 80 belgidan oshmasin")
        if clean_subject not in SUBJECTS:
            raise ValueError(
                "Fan: matematika / fizika / kimyo / biologiya / informatika / "
                "ona_tili / ingliz / tarix / geografiya / boshqa"
            )
        if clean_level not in LEVELS:
            raise ValueError("Bosqich: maktab / tuman / viloyat / respublika")
        if len(clean_class) < 1:
            raise ValueError("Sinf kerak")
        if len(clean_class) > 80:
            raise ValueError("Sinf nomi 80 belgidan oshmasin")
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
                raise ValueError("Shu ishtirok raqami allaqachon bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "panelId": panel["id"],
            "number": clean_number,
            "studentName": clean_student,
            "subject": clean_subject,
            "className": clean_class,
            "level": clean_level,
            "score": clean_score,
            "status": "ariza",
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
        student_name: str,
        subject: str = "matematika",
        class_name: str = "",
        level: str = "maktab",
        score: float | int | str = 0,
        contact: str = "",
        note: str = "",
        number: str = "",
        status: str = "ariza",
    ) -> dict[str, Any]:
        panel = self.panels.get(panel_id)
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Panel topilmadi yoki ruxsat yo‘q")

        result = self.add_entry_public(
            panel["code"],
            student_name,
            subject,
            class_name,
            level,
            score,
            contact,
            note,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: ariza / qabul / tayyorlov / ishtirok / golib / arxiv"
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
            raise ValueError("Ishtirokchi topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: ariza / qabul / tayyorlov / ishtirok / golib / arxiv"
            )
        entry["status"] = clean_status
        if action is not None:
            clean_action = action.strip()
            if len(clean_action) > 600:
                raise ValueError("Izoh matni 600 belgidan oshmasin")
            entry["action"] = clean_action
        if score is not None:
            entry["score"] = _parse_score(score)
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Ishtirokchi topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.entries[entry_id]

    def _subject_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in SUBJECTS}
        for entry in entries:
            counts[entry["subject"]] = counts.get(entry["subject"], 0) + 1
        return counts

    def _status_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for entry in entries:
            counts[entry["status"]] = counts.get(entry["status"], 0) + 1
        return counts

    def _level_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in LEVELS}
        for entry in entries:
            counts[entry["level"]] = counts.get(entry["level"], 0) + 1
        return counts

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, Any]:
        scores = [float(r["score"]) for r in entries]
        avg = round(sum(scores) / len(scores), 1) if scores else 0.0
        high = sum(1 for s in scores if s >= HIGH_SCORE)
        return {
            "entriesCount": len(entries),
            "applicationCount": sum(1 for r in entries if r["status"] == "ariza"),
            "acceptedCount": sum(1 for r in entries if r["status"] == "qabul"),
            "prepCount": sum(1 for r in entries if r["status"] == "tayyorlov"),
            "competingCount": sum(1 for r in entries if r["status"] == "ishtirok"),
            "winnerCount": sum(1 for r in entries if r["status"] == "golib"),
            "archivedCount": sum(1 for r in entries if r["status"] == "arxiv"),
            "averageScore": avg,
            "highScoreCount": high,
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
            "subjects": SUBJECTS,
            "subjectLabels": SUBJECT_LABELS,
            "levels": LEVELS,
            "levelLabels": LEVEL_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "subjectCounts": self._subject_counts(entries),
            "statusCounts": self._status_counts(entries),
            "levelCounts": self._level_counts(entries),
            "highScore": HIGH_SCORE,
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
                    "subjectCounts": self._subject_counts(entries),
                    "statusCounts": self._status_counts(entries),
                    "levelCounts": self._level_counts(entries),
                }
            )
        return {
            "staff": staff,
            "panels": payload,
            "subjects": SUBJECTS,
            "subjectLabels": SUBJECT_LABELS,
            "levels": LEVELS,
            "levelLabels": LEVEL_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "highScore": HIGH_SCORE,
        }


store = Store()
