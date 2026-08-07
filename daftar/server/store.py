"""In-memory store for DAFTAR — elektron sinf daftari."""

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

MARK_KINDS = [
    "joriy",
    "ogzaki",
    "yozma",
    "nazorat",
    "uyvazifa",
    "chorak",
    "yillik",
]

MARK_KIND_LABELS = {
    "joriy": "Joriy baho",
    "ogzaki": "Og‘zaki javob",
    "yozma": "Yozma ish",
    "nazorat": "Nazorat ishi",
    "uyvazifa": "Uy vazifa",
    "chorak": "Chorak bahosi",
    "yillik": "Yillik baho",
}

HOURS = ["1", "2", "3", "4", "5", "6"]

HOUR_LABELS = {
    "1": "1-soat",
    "2": "2-soat",
    "3": "3-soat",
    "4": "4-soat",
    "5": "5-soat",
    "6": "6-soat",
}

STATUSES = [
    "yozildi",
    "tekshirildi",
    "tasdiqlandi",
    "tuzatildi",
    "yopiq",
    "arxiv",
]

STATUS_LABELS = {
    "yozildi": "Yozildi",
    "tekshirildi": "Tekshirildi",
    "tasdiqlandi": "Tasdiqlandi",
    "tuzatildi": "Tuzatildi",
    "yopiq": "Yopiq",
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
        raise ValueError("Yozuv raqami kerak")
    if len(clean) > 40:
        raise ValueError("Yozuv raqami 40 belgidan oshmasin")
    return clean


def _next_entry_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"D-{seq:02d}/26"


def _parse_grade(grade: int | str | None) -> int | None:
    if grade is None or grade == "":
        return None
    try:
        value = int(grade)
    except (TypeError, ValueError) as exc:
        raise ValueError("Baho 1 dan 5 gacha butun son") from exc
    if value < 1 or value > 5:
        raise ValueError("Baho 1 dan 5 gacha")
    return value


class Store:
    def __init__(self) -> None:
        self.teachers: dict[str, dict[str, Any]] = {}
        self.daftars: dict[str, dict[str, Any]] = {}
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
        daftar_id = str(uuid.uuid4())
        self.daftars[daftar_id] = {
            "id": daftar_id,
            "name": "7-A sinf daftari",
            "school": "1-son maktab",
            "code": "7ADAFT",
            "className": "7-A",
            "term": "2025–2026",
            "status": "ochiq",
            "teacherId": tid,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "D-01/26",
                "title": "Kvadrat tenglamalar",
                "subject": "matematika",
                "markKind": "joriy",
                "hour": "2",
                "date": "2026-03-10",
                "student": "Asadbek Mirzayev",
                "className": "7-A",
                "teacher": "Dilnoza Karimova",
                "grade": 4,
                "status": "tasdiqlandi",
                "contact": "+998901110011",
                "notes": "Doskada yechim to‘liq ko‘rsatildi.",
            },
            {
                "number": "D-02/26",
                "title": "Nazorat — algebra",
                "subject": "matematika",
                "markKind": "nazorat",
                "hour": "3",
                "date": "2026-03-12",
                "student": "Malika Yusupova",
                "className": "7-A",
                "teacher": "Dilnoza Karimova",
                "grade": 5,
                "status": "tekshirildi",
                "contact": "malika@maternal.uz",
                "notes": "Barcha misollar to‘g‘ri.",
            },
            {
                "number": "D-03/26",
                "title": "Present Perfect",
                "subject": "ingliz",
                "markKind": "ogzaki",
                "hour": "1",
                "date": "2026-03-11",
                "student": "Javlon Rahimov",
                "className": "7-A",
                "teacher": "Sevara Aliyeva",
                "grade": 3,
                "status": "yozildi",
                "contact": "+998907770022",
                "notes": "Og‘zaki javob qisman to‘g‘ri.",
            },
            {
                "number": "D-04/26",
                "title": "Uy vazifa — matn tahlili",
                "subject": "ona_tili",
                "markKind": "uyvazifa",
                "hour": "4",
                "date": "2026-03-09",
                "student": "Aziza Nematova",
                "className": "7-A",
                "teacher": "Nodira Saidova",
                "grade": None,
                "status": "yozildi",
                "contact": "nodira@maktab.uz",
                "notes": "Vazifa topshirildi — baho qo‘yiladi.",
            },
            {
                "number": "D-05/26",
                "title": "2-chorak yakuni",
                "subject": "fizika",
                "markKind": "chorak",
                "hour": "5",
                "date": "2026-02-28",
                "student": "Behruz Saidov",
                "className": "7-A",
                "teacher": "Olim Hasanov",
                "grade": 4,
                "status": "yopiq",
                "contact": "+998933330033",
                "notes": "Chorak bahosi jurnalga kiritildi.",
            },
            {
                "number": "D-06/26",
                "title": "Laboratoriya — arxiv",
                "subject": "kimyo",
                "markKind": "yozma",
                "hour": "6",
                "date": "2025-12-15",
                "student": "Lola Karimova",
                "className": "7-A",
                "teacher": "Dilnoza Karimova",
                "grade": 5,
                "status": "arxiv",
                "contact": "+998944440044",
                "notes": "O‘tgan yarim yillik yozuvi.",
            },
        ]
        for item in samples:
            eid = str(uuid.uuid4())
            now = _now().isoformat()
            self.entries[eid] = {
                "id": eid,
                "daftarId": daftar_id,
                "number": item["number"],
                "title": item["title"],
                "subject": item["subject"],
                "markKind": item["markKind"],
                "hour": item["hour"],
                "date": item["date"],
                "student": item["student"],
                "className": item["className"],
                "teacher": item["teacher"],
                "grade": item["grade"],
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

    def create_daftar(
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
            raise ValueError("Daftar va maktab nomi kerak")
        did = str(uuid.uuid4())
        code = _code()
        while self.daftar_by_code(code):
            code = _code()
        row = {
            "id": did,
            "name": clean_name,
            "school": clean_school,
            "code": code,
            "className": clean_class,
            "term": clean_term,
            "status": "ochiq",
            "teacherId": teacher["id"],
            "createdAt": _now().isoformat(),
        }
        self.daftars[did] = row
        return self._enrich_daftar(row)

    def daftars_for_teacher(self, teacher_id: str) -> list[dict[str, Any]]:
        return [d for d in self.daftars.values() if d["teacherId"] == teacher_id]

    def daftar_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.daftars.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_entries(self, daftar_id: str) -> list[dict[str, Any]]:
        rows = [e for e in self.entries.values() if e["daftarId"] == daftar_id]
        status_rank = {
            "yozildi": 0,
            "tekshirildi": 1,
            "tasdiqlandi": 2,
            "tuzatildi": 3,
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

    def _enrich_daftar(self, daftar: dict[str, Any]) -> dict[str, Any]:
        return {
            **daftar,
            "statusLabel": "Ochiq" if daftar["status"] == "ochiq" else daftar["status"],
        }

    def _enrich_entry(
        self,
        entry: dict[str, Any],
        *,
        public: bool = False,
    ) -> dict[str, Any]:
        subject = entry.get("subject") or "boshqa"
        mark_kind = entry.get("markKind") or "joriy"
        hour = entry.get("hour") or "1"
        status = entry.get("status") or "yozildi"
        grade = entry.get("grade")
        base = {
            **entry,
            "subjectLabel": SUBJECT_LABELS.get(subject, subject),
            "markKindLabel": MARK_KIND_LABELS.get(mark_kind, mark_kind),
            "hourLabel": HOUR_LABELS.get(hour, hour),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isWritten": status == "yozildi",
            "isChecked": status == "tekshirildi",
            "isConfirmed": status == "tasdiqlandi",
            "isCorrected": status == "tuzatildi",
            "isClosed": status == "yopiq",
            "isArchived": status == "arxiv",
            "isOpen": status in ("yozildi", "tekshirildi", "tuzatildi"),
            "hasGrade": grade is not None,
            "isHighGrade": grade is not None and int(grade) >= 5,
            "isLowGrade": grade is not None and int(grade) <= 2,
        }
        if public:
            base.pop("contact", None)
        return base

    def _validate_entry_fields(
        self,
        title: str,
        subject: str,
        mark_kind: str,
        hour: str,
        date: str,
        student: str,
        class_name: str,
        teacher: str,
        grade: int | str | None,
        contact: str,
        notes: str,
    ) -> dict[str, Any]:
        clean_title = title.strip()
        clean_subject = subject.strip().lower()
        clean_mark = mark_kind.strip().lower()
        clean_hour = hour.strip()
        clean_date = (date or "").strip()
        clean_student = student.strip()
        clean_class = class_name.strip()
        clean_teacher = teacher.strip()
        clean_grade = _parse_grade(grade)
        clean_contact = contact.strip()
        clean_notes = notes.strip()

        if len(clean_title) < 2:
            raise ValueError("Mavzu juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_subject not in SUBJECTS:
            raise ValueError(
                "Fan: matematika / ona_tili / ingliz / fizika / kimyo / "
                "biologiya / tarix / informatika / boshqa"
            )
        if clean_mark not in MARK_KINDS:
            raise ValueError(
                "Baho turi: joriy / ogzaki / yozma / nazorat / "
                "uyvazifa / chorak / yillik"
            )
        if clean_hour not in HOURS:
            raise ValueError("Soat: 1 / 2 / 3 / 4 / 5 / 6")
        if clean_date and len(clean_date) > 40:
            raise ValueError("Sana 40 belgidan oshmasin")
        if len(clean_student) < 2:
            raise ValueError("O‘quvchi ismi kerak")
        if len(clean_student) > 80:
            raise ValueError("O‘quvchi ismi 80 belgidan oshmasin")
        if len(clean_class) < 1:
            raise ValueError("Sinf kerak")
        if len(clean_class) > 40:
            raise ValueError("Sinf 40 belgidan oshmasin")
        if len(clean_teacher) < 2:
            raise ValueError("O‘qituvchi ismi kerak")
        if len(clean_teacher) > 80:
            raise ValueError("O‘qituvchi ismi 80 belgidan oshmasin")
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
            "subject": clean_subject,
            "markKind": clean_mark,
            "hour": clean_hour,
            "date": clean_date,
            "student": clean_student,
            "className": clean_class,
            "teacher": clean_teacher,
            "grade": clean_grade,
            "contact": clean_contact,
            "notes": clean_notes,
        }

    def add_entry_public(
        self,
        code: str,
        title: str,
        subject: str = "boshqa",
        mark_kind: str = "joriy",
        hour: str = "1",
        date: str = "",
        student: str = "",
        class_name: str = "",
        teacher: str = "",
        grade: int | str | None = None,
        contact: str = "",
        notes: str = "",
        number: str = "",
    ) -> dict[str, Any]:
        daftar = self.daftar_by_code(code)
        if not daftar:
            raise ValueError("Daftar kodi topilmadi")
        if daftar["status"] != "ochiq":
            raise ValueError("Daftar yopiq")

        existing = self._sorted_entries(daftar["id"])
        clean_number = (
            _norm_number(number) if number.strip() else _next_entry_number(existing)
        )
        fields = self._validate_entry_fields(
            title,
            subject,
            mark_kind,
            hour,
            date,
            student,
            class_name,
            teacher,
            grade,
            contact,
            notes,
        )

        for existing_row in self.entries.values():
            if (
                existing_row["daftarId"] == daftar["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu yozuv raqami allaqachon bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "daftarId": daftar["id"],
            "number": clean_number,
            **fields,
            "status": "yozildi",
            "createdAt": now,
            "updatedAt": now,
        }
        self.entries[eid] = row
        return self._enrich_entry(row, public=True)

    def add_entry_teacher(
        self,
        teacher: dict[str, Any],
        daftar_id: str,
        title: str,
        subject: str = "boshqa",
        mark_kind: str = "joriy",
        hour: str = "1",
        date: str = "",
        student: str = "",
        class_name: str = "",
        teacher_name: str = "",
        grade: int | str | None = None,
        contact: str = "",
        notes: str = "",
        number: str = "",
        status: str = "yozildi",
    ) -> dict[str, Any]:
        daftar = self.daftars.get(daftar_id)
        if not daftar or daftar["teacherId"] != teacher["id"]:
            raise ValueError("Daftar topilmadi yoki ruxsat yo‘q")

        result = self.add_entry_public(
            daftar["code"],
            title,
            subject,
            mark_kind,
            hour,
            date,
            student,
            class_name,
            teacher_name,
            grade,
            contact,
            notes,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yozildi / tekshirildi / tasdiqlandi / "
                "tuzatildi / yopiq / arxiv"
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
        grade: int | str | None = None,
        notes: str | None = None,
    ) -> dict[str, Any]:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Yozuv topilmadi")
        daftar = self.daftars.get(entry["daftarId"])
        if not daftar or daftar["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yozildi / tekshirildi / tasdiqlandi / "
                "tuzatildi / yopiq / arxiv"
            )
        entry["status"] = clean_status
        if grade is not None:
            entry["grade"] = _parse_grade(grade)
        if notes is not None:
            clean_notes = notes.strip()
            if len(clean_notes) > 800:
                raise ValueError("Izoh 800 belgidan oshmasin")
            if len(clean_notes) < 5:
                raise ValueError("Izoh kamida 5 belgi")
            entry["notes"] = clean_notes
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, teacher: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Yozuv topilmadi")
        daftar = self.daftars.get(entry["daftarId"])
        if not daftar or daftar["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.entries[entry_id]

    def _subject_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in SUBJECTS}
        for item in entries:
            counts[item["subject"]] = counts.get(item["subject"], 0) + 1
        return counts

    def _mark_kind_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {k: 0 for k in MARK_KINDS}
        for item in entries:
            counts[item["markKind"]] = counts.get(item["markKind"], 0) + 1
        return counts

    def _status_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for item in entries:
            counts[item["status"]] = counts.get(item["status"], 0) + 1
        return counts

    def _average_grade(self, entries: list[dict[str, Any]]) -> float | None:
        graded = [int(e["grade"]) for e in entries if e.get("grade") is not None]
        if not graded:
            return None
        return round(sum(graded) / len(graded), 2)

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "recordsCount": len(entries),
            "writtenCount": sum(1 for e in entries if e["status"] == "yozildi"),
            "checkedCount": sum(1 for e in entries if e["status"] == "tekshirildi"),
            "confirmedCount": sum(1 for e in entries if e["status"] == "tasdiqlandi"),
            "correctedCount": sum(1 for e in entries if e["status"] == "tuzatildi"),
            "closedCount": sum(1 for e in entries if e["status"] == "yopiq"),
            "archivedCount": sum(1 for e in entries if e["status"] == "arxiv"),
            "withGradeCount": sum(1 for e in entries if e.get("grade") is not None),
            "highGradeCount": sum(
                1 for e in entries if e.get("grade") is not None and int(e["grade"]) >= 5
            ),
            "lowGradeCount": sum(
                1 for e in entries if e.get("grade") is not None and int(e["grade"]) <= 2
            ),
            "averageGrade": self._average_grade(entries),
        }

    def public_daftar_view(self, code: str) -> dict[str, Any] | None:
        daftar = self.daftar_by_code(code)
        if not daftar:
            return None
        person = self.teachers.get(daftar.get("teacherId", ""), {})
        raw = [
            e
            for e in self._sorted_entries(daftar["id"])
            if e["status"] != "arxiv"
        ]
        entries = [self._enrich_entry(e, public=True) for e in raw]
        enriched = self._enrich_daftar(daftar)
        return {
            "daftar": {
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
            "markKinds": MARK_KINDS,
            "markKindLabels": MARK_KIND_LABELS,
            "hours": HOURS,
            "hourLabels": HOUR_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "subjectCounts": self._subject_counts(entries),
            "markKindCounts": self._mark_kind_counts(entries),
            "statusCounts": self._status_counts(entries),
        }

    def teacher_daftars(self, teacher: dict[str, Any]) -> dict[str, Any]:
        daftars = self.daftars_for_teacher(teacher["id"])
        payload = []
        for daftar in daftars:
            entries = [
                self._enrich_entry(e) for e in self._sorted_entries(daftar["id"])
            ]
            enriched = self._enrich_daftar(daftar)
            payload.append(
                {
                    **enriched,
                    "entries": entries,
                    **self._counts(entries),
                    "subjectCounts": self._subject_counts(entries),
                    "markKindCounts": self._mark_kind_counts(entries),
                    "statusCounts": self._status_counts(entries),
                }
            )
        return {
            "teacher": teacher,
            "daftars": payload,
            "subjects": SUBJECTS,
            "subjectLabels": SUBJECT_LABELS,
            "markKinds": MARK_KINDS,
            "markKindLabels": MARK_KIND_LABELS,
            "hours": HOURS,
            "hourLabels": HOUR_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
