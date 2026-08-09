"""In-memory store for YILNOMA — maktab yilnomasi (yillik kitob)."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


PILLARS = [
    "muharrir",
    "fotosuratchi",
    "oquvchi",
    "oqituvchi",
    "sinf_rahbar",
    "ota_ona",
    "tahririyat",
]

PILLAR_LABELS = {
    "muharrir": "Muharrir",
    "fotosuratchi": "Fotosuratchi",
    "oquvchi": "O‘quvchi",
    "oqituvchi": "O‘qituvchi",
    "sinf_rahbar": "Sinf rahbari",
    "ota_ona": "Ota-ona",
    "tahririyat": "Tahririyat",
}

KINDS = [
    "xotira",
    "surat",
    "yutuq",
    "iqtibos",
    "tadbir",
    "sinf_sahifa",
    "boshqa",
]

KIND_LABELS = {
    "xotira": "Xotira",
    "surat": "Surat",
    "yutuq": "Yutuq",
    "iqtibos": "Iqtibos",
    "tadbir": "Tadbir",
    "sinf_sahifa": "Sinf sahifasi",
    "boshqa": "Boshqa",
}

RHYTHMS = [
    "matn",
    "foto_sahifa",
    "kollaj",
    "intervyu",
    "xronologiya",
    "grafik",
    "boshqa",
]

RHYTHM_LABELS = {
    "matn": "Matn",
    "foto_sahifa": "Foto-sahifa",
    "kollaj": "Kollaj",
    "intervyu": "Intervyu",
    "xronologiya": "Xronologiya",
    "grafik": "Grafik",
    "boshqa": "Boshqa format",
}

STATUSES = [
    "kutilmoqda",
    "yozilmoqda",
    "tahrirda",
    "qayta",
    "chop",
    "arxiv",
]

STATUS_LABELS = {
    "kutilmoqda": "Kutilmoqda",
    "yozilmoqda": "Yozilmoqda",
    "tahrirda": "Tahrirda",
    "qayta": "Qayta ko‘rib chiqish",
    "chop": "Chop etishga tayyor",
    "arxiv": "Arxiv",
}

RATING_MIN = 1
RATING_MAX = 5


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _norm_number(value: str) -> str:
    clean = (value or "").strip()
    if len(clean) < 1:
        raise ValueError("Sahifa raqami kerak")
    if len(clean) > 40:
        raise ValueError("Sahifa raqami 40 belgidan oshmasin")
    return clean


def _next_entry_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"YN-{seq:02d}/26"


def _parse_rating(rating: int | str | None) -> int:
    if rating is None or rating == "":
        raise ValueError("Muhimlik darajasi (1–5) kerak")
    try:
        value = int(rating)
    except (TypeError, ValueError) as exc:
        raise ValueError("Muhimlik darajasi butun son (1–5)") from exc
    if value < RATING_MIN or value > RATING_MAX:
        raise ValueError(f"Muhimlik darajasi {RATING_MIN}–{RATING_MAX} oralig‘ida")
    return value


class Store:
    def __init__(self) -> None:
        self.teachers: dict[str, dict[str, Any]] = {}
        self.panels: dict[str, dict[str, Any]] = {}
        self.entries: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}
        self._seed()

    def _seed(self) -> None:
        tid = str(uuid.uuid4())
        self.teachers[tid] = {
            "id": tid,
            "name": "Nilufar Sobirova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        panel_id = str(uuid.uuid4())
        self.panels[panel_id] = {
            "id": panel_id,
            "name": "7-A Yilnoma 2026",
            "school": "1-son maktab",
            "code": "7AYIL",
            "className": "7-A",
            "term": "2025–2026",
            "status": "ochiq",
            "teacherId": tid,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "YN-01/26",
                "title": "Xotira: Birinchi qo‘ng‘iroq",
                "kind": "xotira",
                "rhythm": "matn",
                "pillar": "muharrir",
                "date": "2025-09-02",
                "className": "7-A",
                "author": "Madina Karimova",
                "rating": 5,
                "practice": "200 so‘zlik xotira matni; sinfning yangi yili",
                "nextStep": "Kirish bo‘limiga joylash",
                "status": "chop",
                "contact": "+998901110011",
                "notes": "Muharrir tasdiqladi.",
            },
            {
                "number": "YN-02/26",
                "title": "Surat: Sport bayrami",
                "kind": "surat",
                "rhythm": "foto_sahifa",
                "pillar": "fotosuratchi",
                "date": "2025-10-15",
                "className": "7-A",
                "author": "Sardor Aliyev",
                "rating": 4,
                "practice": "12 ta kadr; eng yaxshi 4 tasi chop uchun",
                "nextStep": "Sport bo‘limiga qo‘shish",
                "status": "tahrirda",
                "contact": "sardor@maktab.uz",
                "notes": "Rang balansi tekshirilishi kerak.",
            },
            {
                "number": "YN-03/26",
                "title": "Yutuq: Olimpiada medali",
                "kind": "yutuq",
                "rhythm": "grafik",
                "pillar": "oqituvchi",
                "date": "2026-01-20",
                "className": "7-A",
                "author": "Dilnoza Rahimova",
                "rating": 5,
                "practice": "Medal foto + qisqa biografiya bloki",
                "nextStep": "Yutuqlar sahifasiga joylash",
                "status": "yozilmoqda",
                "contact": "+998907770022",
                "notes": "Biografiya hali qisqa.",
            },
            {
                "number": "YN-04/26",
                "title": "Iqtibos: Sinf shiori",
                "kind": "iqtibos",
                "rhythm": "matn",
                "pillar": "oquvchi",
                "date": "2025-11-05",
                "className": "7-A",
                "author": "Sevara Karimova",
                "rating": 3,
                "practice": "Sinf ovoz bergan 3 ta iqtibosdan bittasi",
                "nextStep": "Muqova ichiga joylash",
                "status": "kutilmoqda",
                "contact": "sevara@maktab.uz",
                "notes": "Yakuniy tanlov kutilmoqda.",
            },
            {
                "number": "YN-05/26",
                "title": "Tadbir: Navro‘z bayrami",
                "kind": "tadbir",
                "rhythm": "kollaj",
                "pillar": "sinf_rahbar",
                "date": "2026-03-21",
                "className": "7-A",
                "author": "Bekzod Hasanov",
                "rating": 4,
                "practice": "Kollaj 8 ta surat + qisqa xronika",
                "nextStep": "Tadbirlar bo‘limiga qo‘shish",
                "status": "qayta",
                "contact": "+998933330033",
                "notes": "Xronika matnini qisqartirish kerak.",
            },
            {
                "number": "YN-06/26",
                "title": "Sinf sahifasi: 6-A arxivi",
                "kind": "sinf_sahifa",
                "rhythm": "xronologiya",
                "pillar": "ota_ona",
                "date": "2025-06-20",
                "className": "6-A",
                "author": "Dilshod Ortiqov",
                "rating": 4,
                "practice": "O‘tgan yil xronologiyasi; 10 ta voqea",
                "nextStep": "Arxiv yilnomasiga olish",
                "status": "arxiv",
                "contact": "+998944440044",
                "notes": "O‘tgan yil yilnomasi yakunlandi.",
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
                "rhythm": item["rhythm"],
                "pillar": item["pillar"],
                "date": item["date"],
                "className": item["className"],
                "author": item["author"],
                "rating": item["rating"],
                "practice": item["practice"],
                "nextStep": item["nextStep"],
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
            "kutilmoqda": 0,
            "yozilmoqda": 1,
            "tahrirda": 2,
            "qayta": 3,
            "chop": 4,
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
        pillar = entry.get("pillar") or "boshqa"
        kind = entry.get("kind") or "boshqa"
        rhythm = entry.get("rhythm") or "boshqa"
        status = entry.get("status") or "kutilmoqda"
        rating = int(entry.get("rating") or 0)
        base = {
            **entry,
            "pillarLabel": PILLAR_LABELS.get(pillar, pillar),
            "kindLabel": KIND_LABELS.get(kind, kind),
            "rhythmLabel": RHYTHM_LABELS.get(rhythm, rhythm),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isWaiting": status == "kutilmoqda",
            "isActive": status == "yozilmoqda",
            "isReviewing": status == "tahrirda",
            "isRevise": status == "qayta",
            "isAccepted": status == "chop",
            "isArchived": status == "arxiv",
            "isOpen": status in ("kutilmoqda", "yozilmoqda", "tahrirda", "qayta"),
            "ratingLabel": f"{rating}/5",
            "isHigh": rating >= 4,
            "isLow": rating <= 2,
        }
        if public:
            base.pop("contact", None)
        return base

    def _validate_entry_fields(
        self,
        title: str,
        kind: str,
        rhythm: str,
        pillar: str,
        date: str,
        class_name: str,
        author: str,
        rating: int | str | None,
        practice: str,
        next_step: str,
        contact: str,
        notes: str,
    ) -> dict[str, Any]:
        clean_title = title.strip()
        clean_kind = kind.strip().lower()
        clean_rhythm = rhythm.strip().lower()
        clean_pillar = pillar.strip().lower()
        clean_date = (date or "").strip()
        clean_class = class_name.strip()
        clean_author = author.strip()
        clean_rating = _parse_rating(rating)
        clean_practice = practice.strip()
        clean_next = next_step.strip()
        clean_contact = contact.strip()
        clean_notes = notes.strip()

        if len(clean_title) < 2:
            raise ValueError("Mavzu juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: xotira / surat / yutuq / iqtibos / "
                "tadbir / sinf_sahifa / boshqa"
            )
        if clean_rhythm not in RHYTHMS:
            raise ValueError(
                "Format: matn / foto_sahifa / kollaj / "
                "intervyu / xronologiya / grafik / boshqa"
            )
        if clean_pillar not in PILLARS:
            raise ValueError(
                "Rol: muharrir / fotosuratchi / oquvchi / oqituvchi / "
                "sinf_rahbar / ota_ona / tahririyat"
            )
        if clean_date and len(clean_date) > 40:
            raise ValueError("Sana 40 belgidan oshmasin")
        if len(clean_class) < 1:
            raise ValueError("Sinf kerak")
        if len(clean_class) > 40:
            raise ValueError("Sinf 40 belgidan oshmasin")
        if len(clean_author) < 2:
            raise ValueError("Muallif ismi kerak")
        if len(clean_author) > 80:
            raise ValueError("Muallif ismi 80 belgidan oshmasin")
        if len(clean_practice) < 5:
            raise ValueError("Sahifa tavsifi kamida 5 belgi")
        if len(clean_practice) > 240:
            raise ValueError("Sahifa tavsifi 240 belgidan oshmasin")
        if len(clean_next) < 5:
            raise ValueError("Keyingi qadam kamida 5 belgi")
        if len(clean_next) > 200:
            raise ValueError("Keyingi qadam 200 belgidan oshmasin")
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
            "rhythm": clean_rhythm,
            "pillar": clean_pillar,
            "date": clean_date,
            "className": clean_class,
            "author": clean_author,
            "rating": clean_rating,
            "practice": clean_practice,
            "nextStep": clean_next,
            "contact": clean_contact,
            "notes": clean_notes,
        }

    def add_entry_public(
        self,
        code: str,
        title: str,
        kind: str = "boshqa",
        rhythm: str = "boshqa",
        pillar: str = "boshqa",
        date: str = "",
        class_name: str = "",
        author: str = "",
        rating: int | str | None = 3,
        practice: str = "",
        next_step: str = "",
        contact: str = "",
        notes: str = "",
        number: str = "",
    ) -> dict[str, Any]:
        panel = self.panel_by_code(code)
        if not panel:
            raise ValueError("Panel topilmadi")
        if panel["status"] != "ochiq":
            raise ValueError("Panel yopiq")

        existing = self._sorted_entries(panel["id"])
        clean_number = (
            _norm_number(number) if number.strip() else _next_entry_number(existing)
        )
        fields = self._validate_entry_fields(
            title,
            kind,
            rhythm,
            pillar,
            date,
            class_name,
            author,
            rating,
            practice,
            next_step,
            contact,
            notes,
        )

        for existing_row in self.entries.values():
            if (
                existing_row["panelId"] == panel["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu sahifa raqami allaqachon bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "panelId": panel["id"],
            "number": clean_number,
            **fields,
            "status": "kutilmoqda",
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
        rhythm: str = "boshqa",
        pillar: str = "boshqa",
        date: str = "",
        class_name: str = "",
        author: str = "",
        rating: int | str | None = 3,
        practice: str = "",
        next_step: str = "",
        contact: str = "",
        notes: str = "",
        number: str = "",
        status: str = "kutilmoqda",
    ) -> dict[str, Any]:
        panel = self.panels.get(panel_id)
        if not panel or panel["teacherId"] != teacher["id"]:
            raise ValueError("Panel topilmadi yoki ruxsat yo‘q")

        result = self.add_entry_public(
            panel["code"],
            title,
            kind,
            rhythm,
            pillar,
            date,
            class_name,
            author,
            rating,
            practice,
            next_step,
            contact,
            notes,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: kutilmoqda / yozilmoqda / tahrirda / "
                "qayta / chop / arxiv"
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
        rating: int | str | None = None,
        notes: str | None = None,
        practice: str | None = None,
        next_step: str | None = None,
    ) -> dict[str, Any]:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Sahifa yozuvi topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: kutilmoqda / yozilmoqda / tahrirda / "
                "qayta / chop / arxiv"
            )
        entry["status"] = clean_status
        if rating is not None:
            entry["rating"] = _parse_rating(rating)
        if notes is not None:
            clean_notes = notes.strip()
            if len(clean_notes) > 800:
                raise ValueError("Izoh 800 belgidan oshmasin")
            if len(clean_notes) < 5:
                raise ValueError("Izoh kamida 5 belgi")
            entry["notes"] = clean_notes
        if practice is not None:
            clean_practice = practice.strip()
            if len(clean_practice) > 240:
                raise ValueError("Sahifa tavsifi 240 belgidan oshmasin")
            if len(clean_practice) < 5:
                raise ValueError("Sahifa tavsifi kamida 5 belgi")
            entry["practice"] = clean_practice
        if next_step is not None:
            clean_next = next_step.strip()
            if len(clean_next) > 200:
                raise ValueError("Keyingi qadam 200 belgidan oshmasin")
            if len(clean_next) < 5:
                raise ValueError("Keyingi qadam kamida 5 belgi")
            entry["nextStep"] = clean_next
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, teacher: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Sahifa yozuvi topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.entries[entry_id]

    def _pillar_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in PILLARS}
        for item in entries:
            counts[item["pillar"]] = counts.get(item["pillar"], 0) + 1
        return counts

    def _kind_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {k: 0 for k in KINDS}
        for item in entries:
            counts[item["kind"]] = counts.get(item["kind"], 0) + 1
        return counts

    def _rhythm_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in RHYTHMS}
        for item in entries:
            counts[item["rhythm"]] = counts.get(item["rhythm"], 0) + 1
        return counts

    def _status_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for item in entries:
            counts[item["status"]] = counts.get(item["status"], 0) + 1
        return counts

    def _rating_stats(self, entries: list[dict[str, Any]]) -> dict[str, Any]:
        ratings = [int(e["rating"]) for e in entries if e.get("rating") is not None]
        total = sum(ratings) if ratings else 0
        average = round(total / len(ratings), 1) if ratings else None
        return {"ratingTotal": total, "averageRating": average}

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "talkCount": len(entries),
            "waitingCount": sum(1 for e in entries if e["status"] == "kutilmoqda"),
            "activeCount": sum(1 for e in entries if e["status"] == "yozilmoqda"),
            "reviewingCount": sum(1 for e in entries if e["status"] == "tahrirda"),
            "reviseCount": sum(1 for e in entries if e["status"] == "qayta"),
            "acceptedCount": sum(1 for e in entries if e["status"] == "chop"),
            "archivedCount": sum(1 for e in entries if e["status"] == "arxiv"),
            "highCount": sum(1 for e in entries if int(e.get("rating") or 0) >= 4),
            "lowCount": sum(1 for e in entries if int(e.get("rating") or 0) <= 2),
            **self._rating_stats(entries),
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
            "pillars": PILLARS,
            "pillarLabels": PILLAR_LABELS,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "rhythms": RHYTHMS,
            "rhythmLabels": RHYTHM_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "ratingMin": RATING_MIN,
            "ratingMax": RATING_MAX,
            "pillarCounts": self._pillar_counts(entries),
            "kindCounts": self._kind_counts(entries),
            "rhythmCounts": self._rhythm_counts(entries),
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
                    "pillarCounts": self._pillar_counts(entries),
                    "kindCounts": self._kind_counts(entries),
                    "rhythmCounts": self._rhythm_counts(entries),
                    "statusCounts": self._status_counts(entries),
                }
            )
        return {
            "teacher": teacher,
            "panels": payload,
            "pillars": PILLARS,
            "pillarLabels": PILLAR_LABELS,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "rhythms": RHYTHMS,
            "rhythmLabels": RHYTHM_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "ratingMin": RATING_MIN,
            "ratingMax": RATING_MAX,
        }


store = Store()
