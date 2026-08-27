"""In-memory store for MODUL — maktab kosmik modul mashg‘uloti jurnali."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


PILLARS = [
    "komandir",
    "muhandis",
    "tibbiyotchi",
    "ekolog",
    "oshpaz",
    "mentor",
    "kuzatuvchi",
    "sinfdosh",
]

PILLAR_LABELS = {
    "komandir": "Komandir",
    "muhandis": "Muhandis",
    "tibbiyotchi": "Tibbiyotchi",
    "ekolog": "Ekolog",
    "oshpaz": "Oshpaz / oziq",
    "mentor": "Mentor",
    "kuzatuvchi": "Kuzatuvchi",
    "sinfdosh": "Sinfdosh",
}

KINDS = [
    "atmosfera",
    "suv_tsikli",
    "oziq",
    "energiya",
    "chiqindi",
    "tibbiyot",
    "yashash",
    "boshqa",
]

KIND_LABELS = {
    "atmosfera": "Atmosfera / havo",
    "suv_tsikli": "Suv tsikli",
    "oziq": "Oziq / ovqat",
    "energiya": "Energiya / quvvat",
    "chiqindi": "Chiqindi / filtrlash",
    "tibbiyot": "Tibbiyot / salomatlik",
    "yashash": "Yashash / uyqu",
    "boshqa": "Boshqa",
}

RHYTHMS = [
    "brifing",
    "mashq",
    "simulyatsiya",
    "checklist",
    "baho",
    "tahlil",
    "hisobot",
    "boshqa",
]

RHYTHM_LABELS = {
    "brifing": "Brifing / reja",
    "mashq": "Mashq / trening",
    "simulyatsiya": "Simulyatsiya",
    "checklist": "Checklist / tekshiruv",
    "baho": "Baho / baholash",
    "tahlil": "Tahlil",
    "hisobot": "Hisobot / xulosa",
    "boshqa": "Boshqa usul",
}

STATUSES = [
    "kutilmoqda",
    "tekshiruvda",
    "tasdiqlandi",
    "qayta",
    "bajarildi",
    "arxiv",
]

STATUS_LABELS = {
    "kutilmoqda": "Kutilmoqda",
    "tekshiruvda": "Tekshiruvda",
    "tasdiqlandi": "Tasdiqlandi",
    "qayta": "Qayta mashq",
    "bajarildi": "Bajarildi",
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
        raise ValueError("Yozuv raqami kerak")
    if len(clean) > 40:
        raise ValueError("Yozuv raqami 40 belgidan oshmasin")
    return clean


def _next_entry_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"MD-{seq:02d}/26"


def _parse_rating(rating: int | str | None) -> int:
    if rating is None or rating == "":
        raise ValueError("Sifat bahosi (1–5) kerak")
    try:
        value = int(rating)
    except (TypeError, ValueError) as exc:
        raise ValueError("Sifat bahosi butun son (1–5)") from exc
    if value < RATING_MIN or value > RATING_MAX:
        raise ValueError(f"Sifat bahosi {RATING_MIN}–{RATING_MAX} oralig‘ida")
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
            "name": "Dilnoza Karimova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        panel_id = str(uuid.uuid4())
        self.panels[panel_id] = {
            "id": panel_id,
            "name": "7-A Modul 2026",
            "school": "1-son maktab",
            "code": "7AMOD",
            "className": "7-A",
            "term": "2025–2026",
            "status": "ochiq",
            "teacherId": tid,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "MD-01/26",
                "title": "Juma — O₂ / CO₂ balans mashqi",
                "kind": "atmosfera",
                "rhythm": "mashq",
                "pillar": "muhandis",
                "date": "2026-09-18",
                "className": "7-A",
                "author": "Madina Karimova",
                "rating": 5,
                "practice": "O₂ 21%; CO₂ 0.4%; filtr 100%; 18 daq",
                "nextStep": "Suv tsikli checklistiga o‘tish",
                "status": "bajarildi",
                "contact": "+998901110011",
                "notes": "Atmosfera paneli to‘liq bajarildi.",
            },
            {
                "number": "MD-02/26",
                "title": "Suv tsikli — qayta ishlash 92%",
                "kind": "suv_tsikli",
                "rhythm": "simulyatsiya",
                "pillar": "ekolog",
                "date": "2026-09-19",
                "className": "7-A",
                "author": "Jasur Normatov",
                "rating": 4,
                "practice": "Qayta ishlash 92%; 12 L; 25 daq",
                "nextStep": "Filtr almashtirish mashqini ulang",
                "status": "tasdiqlandi",
                "contact": "jasur@maktab.uz",
                "notes": "Mentor suv grafiklarini tasdiqladi.",
            },
            {
                "number": "MD-03/26",
                "title": "Oziq — 3 kunlik menyu tekshiruvi",
                "kind": "oziq",
                "rhythm": "checklist",
                "pillar": "oshpaz",
                "date": "2026-09-20",
                "className": "7-A",
                "author": "Sevara Aliyeva",
                "rating": 3,
                "practice": "Kaloriya 2100; suv 2.5 L; zaxira 48 soat",
                "nextStep": "Protein balansini qayta hisoblash",
                "status": "tekshiruvda",
                "contact": "+998907770022",
                "notes": "Protein biroz past.",
            },
            {
                "number": "MD-04/26",
                "title": "Energiya — quyosh paneli yuklama",
                "kind": "energiya",
                "rhythm": "mashq",
                "pillar": "komandir",
                "date": "2026-09-21",
                "className": "7-A",
                "author": "Bekzod Hasanov",
                "rating": 2,
                "practice": "4.2 kW; batareya 68%; 30 daq",
                "nextStep": "Shadow rejimini qayta mashq qilish",
                "status": "kutilmoqda",
                "contact": "bekzod@maktab.uz",
                "notes": "Hali mentor ruxsat bermagan.",
            },
            {
                "number": "MD-05/26",
                "title": "Tibbiyot — uyqu va pulse oximetry",
                "kind": "tibbiyot",
                "rhythm": "tahlil",
                "pillar": "tibbiyotchi",
                "date": "2026-09-22",
                "className": "6-B",
                "author": "Dilnoza Rahimova",
                "rating": 4,
                "practice": "SpO₂ 98%; uyqu 7.2 soat; 20 daq",
                "nextStep": "Yashash zonasi akustikasini qo‘shish",
                "status": "qayta",
                "contact": "+998933330033",
                "notes": "Shovqin darajasi biroz yuqori.",
            },
            {
                "number": "MD-06/26",
                "title": "O‘tgan chorak — modul arxiv",
                "kind": "yashash",
                "rhythm": "hisobot",
                "pillar": "mentor",
                "date": "2025-11-12",
                "className": "6-A",
                "author": "Sardor Ortiqov",
                "rating": 3,
                "practice": "8 ta mashq; 2 ta atmosfera; 2 ta energiya",
                "nextStep": "Arxivga olish",
                "status": "arxiv",
                "contact": "+998944440044",
                "notes": "O‘tgan chorak modul yozuvlari.",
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
        tid = str(uuid.uuid4())
        token = secrets.token_urlsafe(24)
        self.teachers[tid] = {
            "id": tid,
            "name": name.strip(),
            "phone": phone.strip(),
            "createdAt": _now().isoformat(),
        }
        self.tokens[token] = tid
        return {"token": token, "teacher": self._public_teacher(self.teachers[tid])}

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
        panel_id = str(uuid.uuid4())
        code = _code()
        while any(p["code"] == code for p in self.panels.values()):
            code = _code()
        row = {
            "id": panel_id,
            "name": name.strip(),
            "school": school.strip(),
            "code": code,
            "className": (class_name or "").strip(),
            "term": (term or "").strip(),
            "status": "ochiq",
            "teacherId": teacher["id"],
            "createdAt": _now().isoformat(),
        }
        self.panels[panel_id] = row
        return self._public_panel(row)

    def _panel_entries(self, panel_id: str) -> list[dict[str, Any]]:
        rows = [e for e in self.entries.values() if e["panelId"] == panel_id]
        rows.sort(key=lambda e: (e.get("date") or "", e.get("createdAt") or ""), reverse=True)
        return rows

    def _status_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for e in entries:
            st = e.get("status") or "kutilmoqda"
            if st in counts:
                counts[st] += 1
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

    def _pillar_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in PILLARS}
        for item in entries:
            counts[item["pillar"]] = counts.get(item["pillar"], 0) + 1
        return counts

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, Any]:
        ratings = [int(e["rating"]) for e in entries if e.get("rating") is not None]
        average = round(sum(ratings) / len(ratings), 1) if ratings else None
        return {
            "talkCount": len(entries),
            "waitingCount": sum(1 for e in entries if e["status"] == "kutilmoqda"),
            "activeCount": sum(1 for e in entries if e["status"] == "tekshiruvda"),
            "reviewingCount": sum(1 for e in entries if e["status"] == "tasdiqlandi"),
            "reviseCount": sum(1 for e in entries if e["status"] == "qayta"),
            "acceptedCount": sum(1 for e in entries if e["status"] == "bajarildi"),
            "archivedCount": sum(1 for e in entries if e["status"] == "arxiv"),
            "highCount": sum(1 for e in entries if int(e.get("rating") or 0) >= 4),
            "lowCount": sum(1 for e in entries if int(e.get("rating") or 0) <= 2),
            "averageRating": average,
        }

    def _average_rating(self, entries: list[dict[str, Any]]) -> float | None:
        vals = [int(e["rating"]) for e in entries if e.get("rating") is not None]
        if not vals:
            return None
        return round(sum(vals) / len(vals), 1)

    def _enrich_entry(self, entry: dict[str, Any], *, public: bool = False) -> dict[str, Any]:
        rating = int(entry.get("rating") or 0)
        status = entry.get("status") or "kutilmoqda"
        row = {
            "id": entry["id"],
            "panelId": entry["panelId"],
            "number": entry["number"],
            "title": entry["title"],
            "kind": entry["kind"],
            "kindLabel": KIND_LABELS.get(entry["kind"], entry["kind"]),
            "rhythm": entry["rhythm"],
            "rhythmLabel": RHYTHM_LABELS.get(entry["rhythm"], entry["rhythm"]),
            "pillar": entry["pillar"],
            "pillarLabel": PILLAR_LABELS.get(entry["pillar"], entry["pillar"]),
            "date": entry.get("date") or "",
            "className": entry.get("className") or "",
            "author": entry.get("author") or "",
            "rating": rating,
            "practice": entry.get("practice") or "",
            "nextStep": entry.get("nextStep") or "",
            "status": status,
            "statusLabel": STATUS_LABELS.get(status, status),
            "notes": entry.get("notes") or "",
            "createdAt": entry.get("createdAt"),
            "updatedAt": entry.get("updatedAt"),
            "isWaiting": status == "kutilmoqda",
            "isAccepted": status in {"tasdiqlandi", "bajarildi"},
            "isHigh": rating >= 4,
            "isLow": rating <= 2,
        }
        if not public:
            row["contact"] = entry.get("contact") or ""
        return row

    def _public_teacher(self, teacher: dict[str, Any]) -> dict[str, Any]:
        return {
            "id": teacher["id"],
            "name": teacher["name"],
            "phone": teacher["phone"],
        }

    def _public_panel(self, panel: dict[str, Any]) -> dict[str, Any]:
        teacher = self.teachers.get(panel["teacherId"])
        return {
            "id": panel["id"],
            "name": panel["name"],
            "school": panel["school"],
            "code": panel["code"],
            "className": panel.get("className") or "",
            "term": panel.get("term") or "",
            "status": panel.get("status") or "ochiq",
            "teacherName": teacher["name"] if teacher else "",
            "createdAt": panel.get("createdAt"),
        }

    def teacher_panels(self, teacher: dict[str, Any]) -> dict[str, Any]:
        panels = []
        for panel in self.panels.values():
            if panel["teacherId"] != teacher["id"]:
                continue
            raw = self._panel_entries(panel["id"])
            entries = [self._enrich_entry(e) for e in raw]
            panels.append(
                {
                    **self._public_panel(panel),
                    **self._counts(entries),
                    "statusCounts": self._status_counts(entries),
                    "kindCounts": self._kind_counts(entries),
                    "rhythmCounts": self._rhythm_counts(entries),
                    "pillarCounts": self._pillar_counts(entries),
                    "kindLabels": KIND_LABELS,
                    "rhythmLabels": RHYTHM_LABELS,
                    "pillarLabels": PILLAR_LABELS,
                    "entries": entries,
                }
            )
        panels.sort(key=lambda p: p.get("createdAt") or "", reverse=True)
        return {
            "teacher": self._public_teacher(teacher),
            "panels": panels,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "rhythms": RHYTHMS,
            "rhythmLabels": RHYTHM_LABELS,
            "pillars": PILLARS,
            "pillarLabels": PILLAR_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "ratingMin": RATING_MIN,
            "ratingMax": RATING_MAX,
        }

    def public_panel_view(self, code: str) -> dict[str, Any] | None:
        panel = next((p for p in self.panels.values() if p["code"].upper() == code.upper()), None)
        if not panel:
            return None
        raw = [e for e in self._panel_entries(panel["id"]) if e.get("status") != "arxiv"]
        entries = [self._enrich_entry(e, public=True) for e in raw]
        return {
            "panel": self._public_panel(panel),
            "entries": entries,
            **self._counts(entries),
            "statusCounts": self._status_counts(entries),
            "kindCounts": self._kind_counts(entries),
            "rhythmCounts": self._rhythm_counts(entries),
            "pillarCounts": self._pillar_counts(entries),
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "rhythms": RHYTHMS,
            "rhythmLabels": RHYTHM_LABELS,
            "pillars": PILLARS,
            "pillarLabels": PILLAR_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "ratingMin": RATING_MIN,
            "ratingMax": RATING_MAX,
        }

    def _validate_enums(self, kind: str, rhythm: str, pillar: str, status: str) -> None:
        if kind not in KINDS:
            raise ValueError("Noto‘g‘ri modul turi")
        if rhythm not in RHYTHMS:
            raise ValueError("Noto‘g‘ri usul")
        if pillar not in PILLARS:
            raise ValueError("Noto‘g‘ri rol")
        if status not in STATUSES:
            raise ValueError("Noto‘g‘ri holat")

    def _ensure_unique_number(self, panel_id: str, number: str, exclude_id: str | None = None) -> None:
        for eid, entry in self.entries.items():
            if exclude_id and eid == exclude_id:
                continue
            if entry["panelId"] == panel_id and entry["number"] == number:
                raise ValueError("Bu yozuv raqami band")

    def add_entry_public(
        self,
        code: str,
        title: str,
        kind: str,
        rhythm: str,
        pillar: str,
        date: str,
        class_name: str,
        author: str,
        rating: int,
        practice: str,
        next_step: str,
        contact: str,
        notes: str,
        number: str = "",
    ) -> dict[str, Any]:
        panel = next((p for p in self.panels.values() if p["code"].upper() == code.upper()), None)
        if not panel:
            raise ValueError("Panel kodi topilmadi")
        return self._create_entry(
            panel_id=panel["id"],
            title=title,
            kind=kind,
            rhythm=rhythm,
            pillar=pillar,
            date=date,
            class_name=class_name,
            author=author,
            rating=rating,
            practice=practice,
            next_step=next_step,
            contact=contact,
            notes=notes,
            number=number,
            status="kutilmoqda",
            public=True,
        )

    def add_entry_teacher(
        self,
        teacher: dict[str, Any],
        panel_id: str,
        title: str,
        kind: str,
        rhythm: str,
        pillar: str,
        date: str,
        class_name: str,
        author: str,
        rating: int,
        practice: str,
        next_step: str,
        contact: str,
        notes: str,
        number: str = "",
        status: str = "kutilmoqda",
    ) -> dict[str, Any]:
        panel = self.panels.get(panel_id)
        if not panel or panel["teacherId"] != teacher["id"]:
            raise ValueError("Panel topilmadi")
        return self._create_entry(
            panel_id=panel_id,
            title=title,
            kind=kind,
            rhythm=rhythm,
            pillar=pillar,
            date=date,
            class_name=class_name,
            author=author,
            rating=rating,
            practice=practice,
            next_step=next_step,
            contact=contact,
            notes=notes,
            number=number,
            status=status,
            public=False,
        )

    def _create_entry(
        self,
        *,
        panel_id: str,
        title: str,
        kind: str,
        rhythm: str,
        pillar: str,
        date: str,
        class_name: str,
        author: str,
        rating: int,
        practice: str,
        next_step: str,
        contact: str,
        notes: str,
        number: str,
        status: str,
        public: bool,
    ) -> dict[str, Any]:
        self._validate_enums(kind, rhythm, pillar, status)
        rating_val = _parse_rating(rating)
        entries = self._panel_entries(panel_id)
        entry_number = _norm_number(number) if number.strip() else _next_entry_number(entries)
        self._ensure_unique_number(panel_id, entry_number)
        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "panelId": panel_id,
            "number": entry_number,
            "title": title.strip(),
            "kind": kind,
            "rhythm": rhythm,
            "pillar": pillar,
            "date": (date or "").strip(),
            "className": class_name.strip(),
            "author": author.strip(),
            "rating": rating_val,
            "practice": practice.strip(),
            "nextStep": next_step.strip(),
            "status": status,
            "contact": contact.strip(),
            "notes": notes.strip(),
            "createdAt": now,
            "updatedAt": now,
        }
        self.entries[eid] = row
        return self._enrich_entry(row, public=public)

    def set_entry_status(
        self,
        teacher: dict[str, Any],
        entry_id: str,
        status: str,
        rating: int | None = None,
        notes: str | None = None,
        practice: str | None = None,
        next_step: str | None = None,
    ) -> dict[str, Any]:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Yozuv topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["teacherId"] != teacher["id"]:
            raise ValueError("Yozuv topilmadi")
        if status not in STATUSES:
            raise ValueError("Noto‘g‘ri holat")
        entry["status"] = status
        if rating is not None:
            entry["rating"] = _parse_rating(rating)
        if notes is not None:
            entry["notes"] = notes.strip()
        if practice is not None:
            entry["practice"] = practice.strip()
        if next_step is not None:
            entry["nextStep"] = next_step.strip()
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, teacher: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Yozuv topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["teacherId"] != teacher["id"]:
            raise ValueError("Yozuv topilmadi")
        del self.entries[entry_id]


store = Store()
