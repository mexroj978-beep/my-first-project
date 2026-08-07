"""In-memory store for KOMPETENSIYA — soft-skills paneli."""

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
    "muloqot",
    "hamkorlik",
    "masuliyat",
    "tanqidiy",
    "ijodkorlik",
    "ozini_boshqarish",
    "raqamli",
    "boshqa",
]

KIND_LABELS = {
    "muloqot": "Muloqot",
    "hamkorlik": "Hamkorlik",
    "masuliyat": "Mas’uliyat",
    "tanqidiy": "Tanqidiy fikrlash",
    "ijodkorlik": "Ijodkorlik",
    "ozini_boshqarish": "O‘zini boshqarish",
    "raqamli": "Raqamli savodxonlik",
    "boshqa": "Boshqa",
}

STAGES = [
    "boshlangich",
    "rivojlanmoqda",
    "mustahkam",
    "mustaqil",
    "namuna",
    "boshqa",
]

STAGE_LABELS = {
    "boshlangich": "Boshlang‘ich",
    "rivojlanmoqda": "Rivojlanmoqda",
    "mustahkam": "Mustahkam",
    "mustaqil": "Mustaqil",
    "namuna": "Namuna",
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
        raise ValueError("Kompetensiya raqami kerak")
    if len(clean) > 40:
        raise ValueError("Kompetensiya raqami 40 belgidan oshmasin")
    return clean


def _next_entry_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"K-{seq:02d}/26"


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
            "name": "Nodira Yusupova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        panel_id = str(uuid.uuid4())
        self.panels[panel_id] = {
            "id": panel_id,
            "name": "7-A kompetensiya paneli",
            "school": "1-son maktab",
            "code": "7AKOMP",
            "className": "7-A",
            "term": "2025–2026",
            "status": "ochiq",
            "teacherId": tid,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "K-01/26",
                "title": "Guruh ishida tinglash va fikr ulashish",
                "kind": "muloqot",
                "stage": "mustahkam",
                "subject": "ona_tili",
                "date": "2026-03-10",
                "className": "7-A",
                "author": "Jasur Rahimov",
                "rating": 5,
                "insight": "Loyihada navbat bilan gapirdi, savollarga aniq javob berdi",
                "nextStep": "Sinf oldida 2 daqiqalik qisqa nutq",
                "status": "tasdiqlangan",
                "contact": "+998901110011",
                "notes": "Sinf rahbari kuzatuvi.",
            },
            {
                "number": "K-02/26",
                "title": "Jamoa vazifasini taqsimlash",
                "kind": "hamkorlik",
                "stage": "rivojlanmoqda",
                "subject": "tarix",
                "date": "2026-03-11",
                "className": "7-A",
                "author": "Malika Saidova",
                "rating": 4,
                "insight": "Rollarni adolatli taqsimladi, zaifroq a’zolarga yordam berdi",
                "nextStep": "Keyingi loyihada moderatorlik qilish",
                "status": "tekshiruvda",
                "contact": "malika@maternal.uz",
                "notes": "Guruh a’zolari ijobiy baho berdi.",
            },
            {
                "number": "K-03/26",
                "title": "Uy vazifasini o‘z vaqtida topshirish",
                "kind": "masuliyat",
                "stage": "mustaqil",
                "subject": "matematika",
                "date": "2026-03-09",
                "className": "7-A",
                "author": "Sardor Aliyev",
                "rating": 5,
                "insight": "3 hafta ketma-ket muddatni buzmasdan topshirdi",
                "nextStep": "Kichikroq o‘quvchiga mentorlik",
                "status": "loyiha",
                "contact": "+998907770022",
                "notes": "Ota-ona bilan suhbatda qayd etildi.",
            },
            {
                "number": "K-04/26",
                "title": "Masalani bosqichma-bosqich tahlil",
                "kind": "tanqidiy",
                "stage": "boshlangich",
                "subject": "fizika",
                "date": "2026-03-08",
                "className": "7-A",
                "author": "Sevara Karimova",
                "rating": 3,
                "insight": "Gipoteza va isbotni ajratib yozishni boshladi",
                "nextStep": "Har darsda 1 ta «nega?» savoli yozish",
                "status": "loyiha",
                "contact": "nodira@maktab.uz",
                "notes": "Hali mustaqil xulosa zaif.",
            },
            {
                "number": "K-05/26",
                "title": "Yangi poster dizayni",
                "kind": "ijodkorlik",
                "stage": "mustahkam",
                "subject": "informatika",
                "date": "2026-02-28",
                "className": "7-A",
                "author": "Bekzod Hasanov",
                "rating": 4,
                "insight": "Ekotema uchun o‘z maketini yaratdi va taqdim etdi",
                "nextStep": "Maktab gazetasiga material tayyorlash",
                "status": "amalga",
                "contact": "+998933330033",
                "notes": "STEM klubida faol.",
            },
            {
                "number": "K-06/26",
                "title": "Emotsiyani boshqarish — bahs paytida",
                "kind": "ozini_boshqarish",
                "stage": "namuna",
                "subject": "boshqa",
                "date": "2025-12-20",
                "className": "7-A",
                "author": "Dilshod Ortiqov",
                "rating": 4,
                "insight": "Qizg‘in munozarada tinch ohangda qoldi, pauza oldi",
                "nextStep": "Debat klubida kuzatuvchi sifatida ishtirok",
                "status": "arxiv",
                "contact": "+998944440044",
                "notes": "O‘tgan chorak xulosasi.",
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
                "Kompetensiya: muloqot / hamkorlik / masuliyat / tanqidiy / "
                "ijodkorlik / ozini_boshqarish / raqamli / boshqa"
            )
        if clean_stage not in STAGES:
            raise ValueError(
                "Bosqich: boshlangich / rivojlanmoqda / mustahkam / "
                "mustaqil / namuna / boshqa"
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
        if len(clean_author) < 2:
            raise ValueError("O‘quvchi ismi kerak")
        if len(clean_author) > 80:
            raise ValueError("O‘quvchi ismi 80 belgidan oshmasin")
        if len(clean_insight) < 5:
            raise ValueError("Isbot/kuzatuv kamida 5 belgi")
        if len(clean_insight) > 240:
            raise ValueError("Isbot/kuzatuv 240 belgidan oshmasin")
        if len(clean_next) < 5:
            raise ValueError("Rivoj reja kamida 5 belgi")
        if len(clean_next) > 200:
            raise ValueError("Rivoj reja 200 belgidan oshmasin")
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
                raise ValueError("Shu kompetensiya raqami allaqachon bor")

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
            raise ValueError("Kompetensiya yozuvi topilmadi")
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
                raise ValueError("Isbot/kuzatuv 240 belgidan oshmasin")
            if len(clean_insight) < 5:
                raise ValueError("Isbot/kuzatuv kamida 5 belgi")
            entry["insight"] = clean_insight
        if next_step is not None:
            clean_next = next_step.strip()
            if len(clean_next) > 200:
                raise ValueError("Rivoj reja 200 belgidan oshmasin")
            if len(clean_next) < 5:
                raise ValueError("Rivoj reja kamida 5 belgi")
            entry["nextStep"] = clean_next
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, teacher: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Kompetensiya yozuvi topilmadi")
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
            "skillsCount": len(entries),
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
