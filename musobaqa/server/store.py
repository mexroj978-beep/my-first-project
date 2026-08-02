"""In-memory store for MUSOBAQA — maktab musobaqalari."""

from __future__ import annotations

import secrets
import uuid
from datetime import date, datetime, timezone
from typing import Any


SUBJECTS = [
    "matematika",
    "fizika",
    "informatika",
    "ona_tili",
    "ingliz",
    "sport",
    "sanat",
    "boshqa",
]

SUBJECT_LABELS = {
    "matematika": "Matematika",
    "fizika": "Fizika",
    "informatika": "Informatika",
    "ona_tili": "Ona tili",
    "ingliz": "Ingliz tili",
    "sport": "Sport",
    "sanat": "San’at",
    "boshqa": "Boshqa",
}

LEVELS = ["maktab", "tuman", "viloyat", "respublika", "xalqaro"]

LEVEL_LABELS = {
    "maktab": "Maktab",
    "tuman": "Tuman",
    "viloyat": "Viloyat",
    "respublika": "Respublika",
    "xalqaro": "Xalqaro",
}

HIGH_LEVELS = {"respublika", "xalqaro"}
MID_LEVELS = {"tuman", "viloyat"}

STATUSES = ["rejalashtirilgan", "tayyorlanmoqda", "ishtirok", "yakunlandi", "bekor"]

STATUS_LABELS = {
    "rejalashtirilgan": "Rejalashtirilgan",
    "tayyorlanmoqda": "Tayyorlanmoqda",
    "ishtirok": "Ishtirok",
    "yakunlandi": "Yakunlandi",
    "bekor": "Bekor",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _norm_date(value: str) -> str:
    clean = value.strip()
    try:
        parsed = date.fromisoformat(clean)
    except ValueError as exc:
        raise ValueError("Sana YYYY-MM-DD formatida bo‘lsin") from exc
    return parsed.isoformat()


def _norm_time(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        return ""
    parts = clean.split(":")
    if len(parts) != 2:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
    try:
        hour = int(parts[0])
        minute = int(parts[1])
    except ValueError as exc:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin") from exc
    if hour < 0 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
    return f"{hour:02d}:{minute:02d}"


class Store:
    def __init__(self) -> None:
        self.staff: dict[str, dict[str, Any]] = {}
        self.offices: dict[str, dict[str, Any]] = {}
        self.entries: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> staff_id
        self._seed()

    def _seed(self) -> None:
        staff_id = str(uuid.uuid4())
        self.staff[staff_id] = {
            "id": staff_id,
            "name": "Nilufar Saidova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        office_id = str(uuid.uuid4())
        self.offices[office_id] = {
            "id": office_id,
            "name": "1-son maktab musobaqa markazi",
            "school": "1-son maktab",
            "code": "7AMSBQ",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "title": "Matematika olimpiadasi",
                "studentName": "Aziza Karimova",
                "className": "7-A",
                "contestDate": "2026-08-10",
                "contestTime": "09:00",
                "subject": "matematika",
                "level": "tuman",
                "status": "tayyorlanmoqda",
                "place": "Tuman ta’lim bo‘limi zali",
                "result": "",
                "detail": "2-bosqichga tayyorgarlik",
            },
            {
                "title": "Informatika hackathon",
                "studentName": "Jasur Aliyev",
                "className": "8-B",
                "contestDate": "2026-08-15",
                "contestTime": "10:30",
                "subject": "informatika",
                "level": "viloyat",
                "status": "rejalashtirilgan",
                "place": "IT Park",
                "result": "",
                "detail": "Jamoa: 3 kishi",
            },
            {
                "title": "Futbol kubogi",
                "studentName": "Sardor Toshmatov",
                "className": "9-A",
                "contestDate": "2026-08-01",
                "contestTime": "16:00",
                "subject": "sport",
                "level": "maktab",
                "status": "ishtirok",
                "place": "Maktab stadioni",
                "result": "",
                "detail": "Yarim final",
            },
            {
                "title": "Ingliz tili speach contest",
                "studentName": "Madina Yusupova",
                "className": "10-A",
                "contestDate": "2026-07-28",
                "contestTime": "11:00",
                "subject": "ingliz",
                "level": "respublika",
                "status": "yakunlandi",
                "place": "Toshkent",
                "result": "2-o‘rin",
                "detail": "Diplom berildi",
            },
            {
                "title": "Fizika fan olimpiadasi",
                "studentName": "Dilshod Rahimov",
                "className": "11-B",
                "contestDate": "2026-07-20",
                "contestTime": "09:30",
                "subject": "fizika",
                "level": "xalqaro",
                "status": "bekor",
                "place": "Online",
                "result": "",
                "detail": "Viza kechikishi sababli",
            },
        ]
        for sample in samples:
            eid = str(uuid.uuid4())
            created = _now()
            self.entries[eid] = {
                "id": eid,
                "officeId": office_id,
                "title": sample["title"],
                "studentName": sample["studentName"],
                "className": sample["className"],
                "contestDate": sample["contestDate"],
                "contestTime": sample["contestTime"],
                "subject": sample["subject"],
                "level": sample["level"],
                "status": sample["status"],
                "place": sample["place"],
                "result": sample["result"],
                "detail": sample["detail"],
                "createdAt": created.isoformat(),
                "updatedAt": created.isoformat(),
            }

    def register_staff(self, name: str, phone: str) -> dict[str, Any]:
        staff_id = str(uuid.uuid4())
        person = {
            "id": staff_id,
            "name": name.strip(),
            "phone": phone.strip(),
            "createdAt": _now().isoformat(),
        }
        self.staff[staff_id] = person
        token = secrets.token_urlsafe(24)
        self.tokens[token] = staff_id
        return {"token": token, "staff": person}

    def staff_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        sid = self.tokens.get(token)
        if not sid:
            return None
        return self.staff.get(sid)

    def create_office(
        self,
        staff: dict[str, Any],
        name: str,
        school: str,
        term: str = "",
    ) -> dict[str, Any]:
        clean_term = (term or "").strip()
        if len(clean_term) > 40:
            raise ValueError("Chorak / muddat 40 belgidan oshmasin")

        office_id = str(uuid.uuid4())
        for _ in range(20):
            code = _code(6)
            if not any(o["code"] == code for o in self.offices.values()):
                break
        else:
            code = uuid.uuid4().hex[:6].upper()

        row = {
            "id": office_id,
            "name": name.strip(),
            "school": school.strip(),
            "code": code,
            "term": clean_term,
            "status": "ochiq",
            "staffId": staff["id"],
            "createdAt": _now().isoformat(),
        }
        self.offices[office_id] = row
        return self._enrich_office(row)

    def offices_for_staff(self, staff_id: str) -> list[dict[str, Any]]:
        return sorted(
            [o for o in self.offices.values() if o["staffId"] == staff_id],
            key=lambda o: o["createdAt"],
            reverse=True,
        )

    def office_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.offices.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_entries(self, office_id: str) -> list[dict[str, Any]]:
        rows = [e for e in self.entries.values() if e["officeId"] == office_id]
        rows.sort(
            key=lambda e: (
                e["contestDate"],
                e["contestTime"],
                e["title"].lower(),
                e["studentName"].lower(),
            ),
            reverse=True,
        )
        return rows

    def _enrich_office(self, office: dict[str, Any]) -> dict[str, Any]:
        return {
            **office,
            "statusLabel": "Ochiq" if office["status"] == "ochiq" else office["status"],
        }

    def _enrich_entry(self, entry: dict[str, Any]) -> dict[str, Any]:
        level = entry.get("level") or "maktab"
        return {
            **entry,
            "subjectLabel": SUBJECT_LABELS.get(entry["subject"], entry["subject"]),
            "statusLabel": STATUS_LABELS.get(entry["status"], entry["status"]),
            "level": level,
            "levelLabel": LEVEL_LABELS.get(level, level),
            "isOpen": entry["status"]
            in {"rejalashtirilgan", "tayyorlanmoqda", "ishtirok"},
            "isActive": entry["status"] == "ishtirok",
            "isHigh": level in HIGH_LEVELS,
            "isMid": level in MID_LEVELS,
            "isSchool": level == "maktab",
        }

    def add_entry(
        self,
        staff: dict[str, Any],
        office_id: str,
        title: str,
        student_name: str,
        class_name: str,
        contest_date: str,
        contest_time: str = "",
        subject: str = "matematika",
        level: str = "maktab",
        status: str = "rejalashtirilgan",
        place: str = "",
        result: str = "",
        detail: str = "",
    ) -> dict[str, Any]:
        office = self.offices.get(office_id)
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Markaz topilmadi yoki ruxsat yo‘q")

        clean_title = title.strip()
        clean_student = student_name.strip()
        clean_class = class_name.strip()
        clean_subject = subject.strip().lower()
        clean_level = level.strip().lower()
        clean_status = status.strip().lower()
        clean_place = (place or "").strip()
        clean_result = (result or "").strip()
        clean_detail = (detail or "").strip()

        if len(clean_title) < 2:
            raise ValueError("Musobaqa nomi juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Musobaqa nomi 120 belgidan oshmasin")
        if len(clean_student) < 2:
            raise ValueError("O‘quvchi ismi juda qisqa")
        if len(clean_student) > 80:
            raise ValueError("O‘quvchi ismi 80 belgidan oshmasin")
        if len(clean_class) < 1:
            raise ValueError("Sinf ko‘rsatilishi shart")
        if len(clean_class) > 20:
            raise ValueError("Sinf 20 belgidan oshmasin")
        if clean_subject not in SUBJECTS:
            raise ValueError(
                "Fan: matematika / fizika / informatika / ona_tili / "
                "ingliz / sport / sanat / boshqa"
            )
        if clean_level not in LEVELS:
            raise ValueError(
                "Daraja: maktab / tuman / viloyat / respublika / xalqaro"
            )
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: rejalashtirilgan / tayyorlanmoqda / ishtirok / "
                "yakunlandi / bekor"
            )
        if len(clean_place) > 120:
            raise ValueError("Joy 120 belgidan oshmasin")
        if len(clean_result) > 80:
            raise ValueError("Natija 80 belgidan oshmasin")
        if len(clean_detail) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")

        clean_date = _norm_date(contest_date)
        clean_time = _norm_time(contest_time)

        for existing in self.entries.values():
            if (
                existing["officeId"] == office_id
                and existing["contestDate"] == clean_date
                and existing["contestTime"] == clean_time
                and existing["studentName"].lower() == clean_student.lower()
                and existing["title"].lower() == clean_title.lower()
            ):
                raise ValueError(
                    "Shu o‘quvchi, musobaqa, sana va vaqt allaqachon bor"
                )

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "officeId": office_id,
            "title": clean_title,
            "studentName": clean_student,
            "className": clean_class,
            "contestDate": clean_date,
            "contestTime": clean_time,
            "subject": clean_subject,
            "level": clean_level,
            "status": clean_status,
            "place": clean_place,
            "result": clean_result,
            "detail": clean_detail,
            "createdAt": now,
            "updatedAt": now,
        }
        self.entries[eid] = row
        return self._enrich_entry(row)

    def set_entry_status(
        self,
        staff: dict[str, Any],
        entry_id: str,
        status: str,
    ) -> dict[str, Any]:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Musobaqa topilmadi")
        office = self.offices.get(entry["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: rejalashtirilgan / tayyorlanmoqda / ishtirok / "
                "yakunlandi / bekor"
            )
        entry["status"] = clean_status
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Musobaqa topilmadi")
        office = self.offices.get(entry["officeId"])
        if not office or office["staffId"] != staff["id"]:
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
        counts = {level: 0 for level in LEVELS}
        for entry in entries:
            level = entry.get("level") or "maktab"
            counts[level] = counts.get(level, 0) + 1
        return counts

    def public_office_view(self, code: str) -> dict[str, Any] | None:
        office = self.office_by_code(code)
        if not office:
            return None
        person = self.staff.get(office.get("staffId", ""), {})
        entries = [
            self._enrich_entry(e) for e in self._sorted_entries(office["id"])
        ]
        enriched = self._enrich_office(office)
        return {
            "office": {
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
            "entriesCount": len(entries),
            "openCount": sum(
                1
                for e in entries
                if e["status"] in {"rejalashtirilgan", "tayyorlanmoqda", "ishtirok"}
            ),
            "activeCount": sum(1 for e in entries if e["status"] == "ishtirok"),
            "doneCount": sum(1 for e in entries if e["status"] == "yakunlandi"),
            "cancelledCount": sum(1 for e in entries if e["status"] == "bekor"),
            "subjects": SUBJECTS,
            "subjectLabels": SUBJECT_LABELS,
            "subjectCounts": self._subject_counts(entries),
            "statusCounts": self._status_counts(entries),
            "levelCounts": self._level_counts(entries),
        }

    def staff_office(self, staff: dict[str, Any]) -> dict[str, Any]:
        offices = self.offices_for_staff(staff["id"])
        payload = []
        for office in offices:
            entries = [
                self._enrich_entry(e) for e in self._sorted_entries(office["id"])
            ]
            enriched = self._enrich_office(office)
            payload.append(
                {
                    **enriched,
                    "entries": entries,
                    "entriesCount": len(entries),
                    "openCount": sum(
                        1
                        for e in entries
                        if e["status"]
                        in {"rejalashtirilgan", "tayyorlanmoqda", "ishtirok"}
                    ),
                    "activeCount": sum(
                        1 for e in entries if e["status"] == "ishtirok"
                    ),
                    "doneCount": sum(
                        1 for e in entries if e["status"] == "yakunlandi"
                    ),
                    "cancelledCount": sum(
                        1 for e in entries if e["status"] == "bekor"
                    ),
                    "subjectCounts": self._subject_counts(entries),
                    "statusCounts": self._status_counts(entries),
                    "levelCounts": self._level_counts(entries),
                }
            )
        return {
            "staff": staff,
            "offices": payload,
            "subjects": SUBJECTS,
            "subjectLabels": SUBJECT_LABELS,
            "levels": LEVELS,
            "levelLabels": LEVEL_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
