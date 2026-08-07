"""In-memory store for TADBIRKORLIK — tadbirkorlik paneli."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


SUBJECTS = [
    "iqtisod",
    "matematika",
    "jamiyat",
    "informatika",
    "tarbiya",
    "ona_tili",
    "fan",
    "boshqa",
]

SUBJECT_LABELS = {
    "iqtisod": "Iqtisod",
    "matematika": "Matematika",
    "jamiyat": "Jamiyat",
    "informatika": "Informatika",
    "tarbiya": "Tarbiya",
    "ona_tili": "Ona tili",
    "fan": "Tabiiy fanlar",
    "boshqa": "Boshqa fan",
}

KINDS = [
    "goya",
    "bozor",
    "mijoz",
    "mahsulot",
    "narx",
    "marketing",
    "moliyaviy_reja",
    "boshqa",
]

KIND_LABELS = {
    "goya": "G‘oya",
    "bozor": "Bozor",
    "mijoz": "Mijoz",
    "mahsulot": "Mahsulot",
    "narx": "Narx",
    "marketing": "Marketing",
    "moliyaviy_reja": "Moliyaviy reja",
    "boshqa": "Boshqa",
}

STAGES = [
    "topish",
    "tekshirish",
    "yasash",
    "sotish",
    "osish",
    "boshqa",
]

STAGE_LABELS = {
    "topish": "Topish",
    "tekshirish": "Tekshirish",
    "yasash": "Yasash",
    "sotish": "Sotish",
    "osish": "O‘sish",
    "boshqa": "Boshqa bosqich",
}

STATUSES = [
    "loyiha",
    "tekshiruvda",
    "tasdiqlangan",
    "amalga",
    "yopiq",
    "arxiv",
]

STATUS_LABELS = {
    "loyiha": "Loyiha",
    "tekshiruvda": "Tekshiruvda",
    "tasdiqlangan": "Tasdiqlangan",
    "amalga": "Amalga oshirildi",
    "yopiq": "Yopiq",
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
        raise ValueError("Mashq raqami kerak")
    if len(clean) > 40:
        raise ValueError("Mashq raqami 40 belgidan oshmasin")
    return clean


def _next_entry_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"T-{seq:02d}/26"


def _parse_rating(rating: int | str | None) -> int:
    if rating is None or rating == "":
        raise ValueError("Baho (1–5) kerak")
    try:
        value = int(rating)
    except (TypeError, ValueError) as exc:
        raise ValueError("Baho butun son (1–5)") from exc
    if value < RATING_MIN or value > RATING_MAX:
        raise ValueError(f"Baho {RATING_MIN}–{RATING_MAX} oralig‘ida")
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
            "name": "7-A Tadbirkorlik paneli",
            "school": "1-son maktab",
            "code": "7ATADB",
            "className": "7-A",
            "term": "2025–2026",
            "status": "ochiq",
            "teacherId": tid,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "T-01/26",
                "title": "Maktabda qayta ishlatiladigan daftar g‘oyasi",
                "kind": "goya",
                "stage": "topish",
                "subject": "iqtisod",
                "date": "2026-03-10",
                "className": "7-A",
                "author": "Jasur Rahimov",
                "rating": 5,
                "insight": "O‘quvchilar daftar qoldiqlarini tashlab yuboradi",
                "nextStep": "3 ta mijoz suhbatini yozish",
                "status": "tasdiqlangan",
                "contact": "+998901110011",
                "notes": "G‘oya topish mashqi.",
            },
            {
                "number": "T-02/26",
                "title": "Bozor: kim daftarni sotib oladi?",
                "kind": "bozor",
                "stage": "tekshirish",
                "subject": "jamiyat",
                "date": "2026-03-11",
                "className": "7-A",
                "author": "Malika Saidova",
                "rating": 4,
                "insight": "Asosiy mijoz — 5–7-sinflar ota-onalari",
                "nextStep": "Oddiy so‘rovnoma tuzish",
                "status": "tekshiruvda",
                "contact": "malika@maktab.uz",
                "notes": "Bozorni tekshirish mashqi.",
            },
            {
                "number": "T-03/26",
                "title": "Mijoz portreti: “Tejamkor ota-ona”",
                "kind": "mijoz",
                "stage": "tekshirish",
                "subject": "tarbiya",
                "date": "2026-03-09",
                "className": "7-A",
                "author": "Sardor Aliyev",
                "rating": 4,
                "insight": "Narx va sifat muvozanati muhim",
                "nextStep": "Mahsulot prototipini chizish",
                "status": "loyiha",
                "contact": "+998907770022",
                "notes": "Mijoz tushunish mashqi.",
            },
            {
                "number": "T-04/26",
                "title": "Mahsulot: 3 xil qayta ishlangan daftar",
                "kind": "mahsulot",
                "stage": "yasash",
                "subject": "informatika",
                "date": "2026-03-08",
                "className": "7-A",
                "author": "Sevara Karimova",
                "rating": 3,
                "insight": "Oddiy dizayn tezroq tayyor bo‘ldi",
                "nextStep": "Narx hisobini qilish",
                "status": "loyiha",
                "contact": "dilnoza@maktab.uz",
                "notes": "Mahsulot yasash mashqi.",
            },
            {
                "number": "T-05/26",
                "title": "Narx: xarajat + foyda jadvali",
                "kind": "narx",
                "stage": "sotish",
                "subject": "matematika",
                "date": "2026-02-28",
                "className": "7-A",
                "author": "Bekzod Hasanov",
                "rating": 5,
                "insight": "Bir dona uchun 8 000 so‘m adekvat",
                "nextStep": "Sinf ichida mini-sotuv",
                "status": "amalga",
                "contact": "+998933330033",
                "notes": "Narxlash mashqi.",
            },
            {
                "number": "T-06/26",
                "title": "Marketing plakat: “Yangi daftar — eski qog‘ozdan”",
                "kind": "marketing",
                "stage": "osish",
                "subject": "ona_tili",
                "date": "2025-12-20",
                "className": "7-A",
                "author": "Dilshod Ortiqov",
                "rating": 4,
                "insight": "Qisqa shior yaxshi esda qoldi",
                "nextStep": "Keyingi chorakga moliyaviy reja",
                "status": "arxiv",
                "contact": "+998944440044",
                "notes": "O‘tgan chorak marketing mashqi.",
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
                "stage": item["stage"],
                "subject": item["subject"],
                "date": item["date"],
                "className": item["className"],
                "author": item["author"],
                "rating": item["rating"],
                "insight": item["insight"],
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
            "loyiha": 0,
            "tekshiruvda": 1,
            "tasdiqlangan": 2,
            "amalga": 3,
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
        stage = entry.get("stage") or "boshqa"
        status = entry.get("status") or "loyiha"
        rating = int(entry.get("rating") or 0)
        base = {
            **entry,
            "subjectLabel": SUBJECT_LABELS.get(subject, subject),
            "kindLabel": KIND_LABELS.get(kind, kind),
            "stageLabel": STAGE_LABELS.get(stage, stage),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isDraft": status == "loyiha",
            "isReviewing": status == "tekshiruvda",
            "isApproved": status == "tasdiqlangan",
            "isActioned": status == "amalga",
            "isClosed": status == "yopiq",
            "isArchived": status == "arxiv",
            "isOpen": status in ("loyiha", "tekshiruvda"),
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
        stage: str,
        subject: str,
        date: str,
        class_name: str,
        author: str,
        rating: int | str | None,
        insight: str,
        next_step: str,
        contact: str,
        notes: str,
    ) -> dict[str, Any]:
        clean_title = title.strip()
        clean_kind = kind.strip().lower()
        clean_stage = stage.strip().lower()
        clean_subject = subject.strip().lower()
        clean_date = (date or "").strip()
        clean_class = class_name.strip()
        clean_author = author.strip()
        clean_rating = _parse_rating(rating)
        clean_insight = insight.strip()
        clean_next = next_step.strip()
        clean_contact = contact.strip()
        clean_notes = notes.strip()

        if len(clean_title) < 2:
            raise ValueError("Mavzu juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: goya / bozor / mijoz / mahsulot / "
                "narx / marketing / moliyaviy_reja / boshqa"
            )
        if clean_stage not in STAGES:
            raise ValueError(
                "Bosqich: topish / tekshirish / yasash / "
                "sotish / osish / boshqa"
            )
        if clean_subject not in SUBJECTS:
            raise ValueError(
                "Fan: iqtisod / matematika / jamiyat / informatika / "
                "tarbiya / ona_tili / fan / boshqa"
            )
        if clean_date and len(clean_date) > 40:
            raise ValueError("Sana 40 belgidan oshmasin")
        if len(clean_class) < 1:
            raise ValueError("Sinf kerak")
        if len(clean_class) > 40:
            raise ValueError("Sinf 40 belgidan oshmasin")
        if len(clean_author) < 2:
            raise ValueError("O‘quvchi ismi kerak")
        if len(clean_author) > 80:
            raise ValueError("O‘quvchi ismi 80 belgidan oshmasin")
        if len(clean_insight) < 5:
            raise ValueError("Fikr kuzatuvi kamida 5 belgi")
        if len(clean_insight) > 240:
            raise ValueError("Fikr kuzatuvi 240 belgidan oshmasin")
        if len(clean_next) < 5:
            raise ValueError("Takomil reja kamida 5 belgi")
        if len(clean_next) > 200:
            raise ValueError("Takomil reja 200 belgidan oshmasin")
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
            "stage": clean_stage,
            "subject": clean_subject,
            "date": clean_date,
            "className": clean_class,
            "author": clean_author,
            "rating": clean_rating,
            "insight": clean_insight,
            "nextStep": clean_next,
            "contact": clean_contact,
            "notes": clean_notes,
        }

    def add_entry_public(
        self,
        code: str,
        title: str,
        kind: str = "boshqa",
        stage: str = "boshqa",
        subject: str = "boshqa",
        date: str = "",
        class_name: str = "",
        author: str = "",
        rating: int | str | None = 3,
        insight: str = "",
        next_step: str = "",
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
            stage,
            subject,
            date,
            class_name,
            author,
            rating,
            insight,
            next_step,
            contact,
            notes,
        )

        for existing_row in self.entries.values():
            if (
                existing_row["panelId"] == panel["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu mashq raqami allaqachon bor")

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
        stage: str = "boshqa",
        subject: str = "boshqa",
        date: str = "",
        class_name: str = "",
        author: str = "",
        rating: int | str | None = 3,
        insight: str = "",
        next_step: str = "",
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
            stage,
            subject,
            date,
            class_name,
            author,
            rating,
            insight,
            next_step,
            contact,
            notes,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: loyiha / tekshiruvda / tasdiqlangan / "
                "amalga / yopiq / arxiv"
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
        insight: str | None = None,
        next_step: str | None = None,
    ) -> dict[str, Any]:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Mashq yozuvi topilmadi")
        panel = self.panels.get(entry["panelId"])
        if not panel or panel["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: loyiha / tekshiruvda / tasdiqlangan / "
                "amalga / yopiq / arxiv"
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
        if insight is not None:
            clean_insight = insight.strip()
            if len(clean_insight) > 240:
                raise ValueError("Fikr kuzatuvi 240 belgidan oshmasin")
            if len(clean_insight) < 5:
                raise ValueError("Fikr kuzatuvi kamida 5 belgi")
            entry["insight"] = clean_insight
        if next_step is not None:
            clean_next = next_step.strip()
            if len(clean_next) > 200:
                raise ValueError("Takomil reja 200 belgidan oshmasin")
            if len(clean_next) < 5:
                raise ValueError("Takomil reja kamida 5 belgi")
            entry["nextStep"] = clean_next
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, teacher: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Mashq yozuvi topilmadi")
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

    def _stage_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STAGES}
        for item in entries:
            counts[item["stage"]] = counts.get(item["stage"], 0) + 1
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
            "ventureCount": len(entries),
            "draftCount": sum(1 for e in entries if e["status"] == "loyiha"),
            "reviewingCount": sum(1 for e in entries if e["status"] == "tekshiruvda"),
            "approvedCount": sum(1 for e in entries if e["status"] == "tasdiqlangan"),
            "actionCount": sum(1 for e in entries if e["status"] == "amalga"),
            "closedCount": sum(1 for e in entries if e["status"] == "yopiq"),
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
            "subjects": SUBJECTS,
            "subjectLabels": SUBJECT_LABELS,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "stages": STAGES,
            "stageLabels": STAGE_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "ratingMin": RATING_MIN,
            "ratingMax": RATING_MAX,
            "subjectCounts": self._subject_counts(entries),
            "kindCounts": self._kind_counts(entries),
            "stageCounts": self._stage_counts(entries),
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
                    "stageCounts": self._stage_counts(entries),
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
            "stages": STAGES,
            "stageLabels": STAGE_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "ratingMin": RATING_MIN,
            "ratingMax": RATING_MAX,
        }


store = Store()
