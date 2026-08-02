"""In-memory store for XULQ — maktab xulq-atvor qaydlari."""

from __future__ import annotations

import secrets
import uuid
from datetime import date, datetime, timezone
from typing import Any


KINDS = ["maqtov", "yordam", "faollik", "ogohlantirish", "intizom", "boshqa"]

KIND_LABELS = {
    "maqtov": "Maqtov",
    "yordam": "Yordam",
    "faollik": "Faollik",
    "ogohlantirish": "Ogohlantirish",
    "intizom": "Intizom",
    "boshqa": "Boshqa",
}

POSITIVE_KINDS = {"maqtov", "yordam", "faollik"}
NEGATIVE_KINDS = {"ogohlantirish", "intizom"}

STATUSES = ["yangi", "ota_xabardor", "korib_chiqildi", "yopildi"]

STATUS_LABELS = {
    "yangi": "Yangi",
    "ota_xabardor": "Ota-ona xabardor",
    "korib_chiqildi": "Ko‘rib chiqildi",
    "yopildi": "Yopildi",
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


def _polarity(kind: str) -> str:
    if kind in POSITIVE_KINDS:
        return "ijobiy"
    if kind in NEGATIVE_KINDS:
        return "salbiy"
    return "neytral"


class Store:
    def __init__(self) -> None:
        self.staff: dict[str, dict[str, Any]] = {}
        self.offices: dict[str, dict[str, Any]] = {}
        self.notes: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> staff_id
        self._seed()

    def _seed(self) -> None:
        staff_id = str(uuid.uuid4())
        self.staff[staff_id] = {
            "id": staff_id,
            "name": "Dilnoza Karimova",
            "phone": "+998901112233",
            "createdAt": _now().isoformat(),
        }
        office_id = str(uuid.uuid4())
        self.offices[office_id] = {
            "id": office_id,
            "name": "1-son maktab xulq jurnali",
            "school": "1-son maktab",
            "code": "7AXULQ",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "studentName": "Aziza Karimova",
                "className": "7-A",
                "noteDate": "2026-08-02",
                "noteTime": "09:15",
                "kind": "maqtov",
                "status": "ota_xabardor",
                "detail": "Darsda faol ishtirok etdi",
                "subject": "Matematika",
            },
            {
                "studentName": "Jasur Aliyev",
                "className": "8-B",
                "noteDate": "2026-08-02",
                "noteTime": "10:40",
                "kind": "ogohlantirish",
                "status": "yangi",
                "detail": "Darsda gaplashib o‘tirdi",
                "subject": "Tarix",
            },
            {
                "studentName": "Madina Yusupova",
                "className": "9-A",
                "noteDate": "2026-08-01",
                "noteTime": "12:00",
                "kind": "yordam",
                "status": "korib_chiqildi",
                "detail": "Sinfdoshiga uy vazifasida yordam berdi",
                "subject": "",
            },
            {
                "studentName": "Sardor Toshmatov",
                "className": "6-V",
                "noteDate": "2026-07-30",
                "noteTime": "11:20",
                "kind": "intizom",
                "status": "yopildi",
                "detail": "Navbatchilikni bajarmadi",
                "subject": "Sinf soati",
            },
            {
                "studentName": "Dilshod Rahimov",
                "className": "10-A",
                "noteDate": "2026-07-29",
                "noteTime": "14:10",
                "kind": "faollik",
                "status": "yangi",
                "detail": "Olimpiada masalalarini yechdi",
                "subject": "Fizika",
            },
        ]
        for sample in samples:
            nid = str(uuid.uuid4())
            created = _now()
            kind = sample["kind"]
            self.notes[nid] = {
                "id": nid,
                "officeId": office_id,
                "studentName": sample["studentName"],
                "className": sample["className"],
                "noteDate": sample["noteDate"],
                "noteTime": sample["noteTime"],
                "kind": kind,
                "polarity": _polarity(kind),
                "status": sample["status"],
                "detail": sample["detail"],
                "subject": sample["subject"],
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

    def _sorted_notes(self, office_id: str) -> list[dict[str, Any]]:
        rows = [n for n in self.notes.values() if n["officeId"] == office_id]
        rows.sort(
            key=lambda n: (
                n["noteDate"],
                n["noteTime"],
                n["studentName"].lower(),
            ),
            reverse=True,
        )
        return rows

    def _enrich_office(self, office: dict[str, Any]) -> dict[str, Any]:
        return {
            **office,
            "statusLabel": "Ochiq" if office["status"] == "ochiq" else office["status"],
        }

    def _enrich_note(self, note: dict[str, Any]) -> dict[str, Any]:
        polarity = note.get("polarity") or _polarity(note["kind"])
        return {
            **note,
            "kindLabel": KIND_LABELS.get(note["kind"], note["kind"]),
            "statusLabel": STATUS_LABELS.get(note["status"], note["status"]),
            "polarity": polarity,
            "polarityLabel": {
                "ijobiy": "Ijobiy",
                "salbiy": "Salbiy",
                "neytral": "Neytral",
            }.get(polarity, polarity),
            "isNew": note["status"] == "yangi",
            "isPositive": polarity == "ijobiy",
            "isNegative": polarity == "salbiy",
        }

    def add_note(
        self,
        staff: dict[str, Any],
        office_id: str,
        student_name: str,
        class_name: str,
        note_date: str,
        note_time: str = "",
        kind: str = "maqtov",
        status: str = "yangi",
        detail: str = "",
        subject: str = "",
    ) -> dict[str, Any]:
        office = self.offices.get(office_id)
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Idora topilmadi yoki ruxsat yo‘q")

        clean_student = student_name.strip()
        clean_class = class_name.strip()
        clean_kind = kind.strip().lower()
        clean_status = status.strip().lower()
        clean_detail = (detail or "").strip()
        clean_subject = (subject or "").strip()

        if len(clean_student) < 2:
            raise ValueError("O‘quvchi ismi juda qisqa")
        if len(clean_student) > 80:
            raise ValueError("O‘quvchi ismi 80 belgidan oshmasin")
        if len(clean_class) < 1:
            raise ValueError("Sinf ko‘rsatilishi shart")
        if len(clean_class) > 20:
            raise ValueError("Sinf 20 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: maqtov / yordam / faollik / ogohlantirish / intizom / boshqa"
            )
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / ota_xabardor / korib_chiqildi / yopildi"
            )
        if len(clean_detail) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")
        if len(clean_subject) > 40:
            raise ValueError("Fan 40 belgidan oshmasin")

        clean_date = _norm_date(note_date)
        clean_time = _norm_time(note_time)

        for existing in self.notes.values():
            if (
                existing["officeId"] == office_id
                and existing["noteDate"] == clean_date
                and existing["noteTime"] == clean_time
                and existing["studentName"].lower() == clean_student.lower()
                and existing["kind"] == clean_kind
            ):
                raise ValueError("Shu o‘quvchi, sana, vaqt va tur allaqachon bor")

        nid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": nid,
            "officeId": office_id,
            "studentName": clean_student,
            "className": clean_class,
            "noteDate": clean_date,
            "noteTime": clean_time,
            "kind": clean_kind,
            "polarity": _polarity(clean_kind),
            "status": clean_status,
            "detail": clean_detail,
            "subject": clean_subject,
            "createdAt": now,
            "updatedAt": now,
        }
        self.notes[nid] = row
        return self._enrich_note(row)

    def set_note_status(
        self,
        staff: dict[str, Any],
        note_id: str,
        status: str,
    ) -> dict[str, Any]:
        note = self.notes.get(note_id)
        if not note:
            raise ValueError("Qayd topilmadi")
        office = self.offices.get(note["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / ota_xabardor / korib_chiqildi / yopildi"
            )
        note["status"] = clean_status
        note["updatedAt"] = _now().isoformat()
        return self._enrich_note(note)

    def delete_note(self, staff: dict[str, Any], note_id: str) -> None:
        note = self.notes.get(note_id)
        if not note:
            raise ValueError("Qayd topilmadi")
        office = self.offices.get(note["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.notes[note_id]

    def _kind_counts(self, notes: list[dict[str, Any]]) -> dict[str, int]:
        counts = {k: 0 for k in KINDS}
        for note in notes:
            counts[note["kind"]] = counts.get(note["kind"], 0) + 1
        return counts

    def _status_counts(self, notes: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for note in notes:
            counts[note["status"]] = counts.get(note["status"], 0) + 1
        return counts

    def _polarity_counts(self, notes: list[dict[str, Any]]) -> dict[str, int]:
        counts = {"ijobiy": 0, "salbiy": 0, "neytral": 0}
        for note in notes:
            pol = note.get("polarity") or _polarity(note["kind"])
            counts[pol] = counts.get(pol, 0) + 1
        return counts

    def public_office_view(self, code: str) -> dict[str, Any] | None:
        office = self.office_by_code(code)
        if not office:
            return None
        person = self.staff.get(office.get("staffId", ""), {})
        notes = [self._enrich_note(n) for n in self._sorted_notes(office["id"])]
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
            "notes": notes,
            "notesCount": len(notes),
            "newCount": sum(1 for n in notes if n["status"] == "yangi"),
            "positiveCount": sum(1 for n in notes if n["polarity"] == "ijobiy"),
            "negativeCount": sum(1 for n in notes if n["polarity"] == "salbiy"),
            "closedCount": sum(1 for n in notes if n["status"] == "yopildi"),
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "kindCounts": self._kind_counts(notes),
            "statusCounts": self._status_counts(notes),
            "polarityCounts": self._polarity_counts(notes),
        }

    def staff_office(self, staff: dict[str, Any]) -> dict[str, Any]:
        offices = self.offices_for_staff(staff["id"])
        payload = []
        for office in offices:
            notes = [self._enrich_note(n) for n in self._sorted_notes(office["id"])]
            enriched = self._enrich_office(office)
            payload.append(
                {
                    **enriched,
                    "notes": notes,
                    "notesCount": len(notes),
                    "newCount": sum(1 for n in notes if n["status"] == "yangi"),
                    "positiveCount": sum(
                        1 for n in notes if n["polarity"] == "ijobiy"
                    ),
                    "negativeCount": sum(
                        1 for n in notes if n["polarity"] == "salbiy"
                    ),
                    "closedCount": sum(1 for n in notes if n["status"] == "yopildi"),
                    "kindCounts": self._kind_counts(notes),
                    "statusCounts": self._status_counts(notes),
                    "polarityCounts": self._polarity_counts(notes),
                }
            )
        return {
            "staff": staff,
            "offices": payload,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
