"""In-memory store for NAVBAT — maktab navbatchiligi."""

from __future__ import annotations

import secrets
import uuid
from datetime import date, datetime, timezone
from typing import Any


KINDS = ["kirish", "koridor", "oshxona", "hovli", "kutubxona", "boshqa"]

KIND_LABELS = {
    "kirish": "Kirish",
    "koridor": "Koridor",
    "oshxona": "Oshxona",
    "hovli": "Hovli",
    "kutubxona": "Kutubxona",
    "boshqa": "Boshqa",
}

SHIFTS = ["ertalab", "kunlik", "kechki"]

SHIFT_LABELS = {
    "ertalab": "Ertalab",
    "kunlik": "Kunlik",
    "kechki": "Kechki",
}

ACTIVE_SHIFTS = {"kunlik"}
MORNING_SHIFTS = {"ertalab"}

STATUSES = ["rejalashtirilgan", "faol", "bajarildi", "ozgartirildi", "bekor"]

STATUS_LABELS = {
    "rejalashtirilgan": "Rejalashtirilgan",
    "faol": "Faol",
    "bajarildi": "Bajarildi",
    "ozgartirildi": "O‘zgartirildi",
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
        self.duties: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> staff_id
        self._seed()

    def _seed(self) -> None:
        staff_id = str(uuid.uuid4())
        self.staff[staff_id] = {
            "id": staff_id,
            "name": "Dilnoza Karimova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        office_id = str(uuid.uuid4())
        self.offices[office_id] = {
            "id": office_id,
            "name": "1-son maktab navbatchiligi",
            "school": "1-son maktab",
            "code": "7ANAVB",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "studentName": "Aziza Karimova",
                "className": "7-A",
                "dutyDate": "2026-08-02",
                "dutyTime": "08:00",
                "kind": "kirish",
                "shift": "ertalab",
                "status": "faol",
                "detail": "Asosiy eshik — ota-onalarni kutib olish",
                "partner": "Madina Yusupova",
            },
            {
                "studentName": "Jasur Aliyev",
                "className": "8-B",
                "dutyDate": "2026-08-02",
                "dutyTime": "10:30",
                "kind": "koridor",
                "shift": "kunlik",
                "status": "rejalashtirilgan",
                "detail": "2-qavat tartibi",
                "partner": "Sardor Toshmatov",
            },
            {
                "studentName": "Madina Yusupova",
                "className": "9-A",
                "dutyDate": "2026-08-01",
                "dutyTime": "12:00",
                "kind": "oshxona",
                "shift": "kunlik",
                "status": "bajarildi",
                "detail": "Navbat tartibi va tozalik",
                "partner": "",
            },
            {
                "studentName": "Sardor Toshmatov",
                "className": "6-V",
                "dutyDate": "2026-07-31",
                "dutyTime": "14:30",
                "kind": "hovli",
                "shift": "kechki",
                "status": "ozgartirildi",
                "detail": "Sport maydoni — almashtirish",
                "partner": "Dilshod Rahimov",
            },
            {
                "studentName": "Dilshod Rahimov",
                "className": "10-A",
                "dutyDate": "2026-07-30",
                "dutyTime": "09:00",
                "kind": "kutubxona",
                "shift": "ertalab",
                "status": "bekor",
                "detail": "Kasallik sababli bekor",
                "partner": "",
            },
        ]
        for sample in samples:
            did = str(uuid.uuid4())
            created = _now()
            self.duties[did] = {
                "id": did,
                "officeId": office_id,
                "studentName": sample["studentName"],
                "className": sample["className"],
                "dutyDate": sample["dutyDate"],
                "dutyTime": sample["dutyTime"],
                "kind": sample["kind"],
                "shift": sample["shift"],
                "status": sample["status"],
                "detail": sample["detail"],
                "partner": sample["partner"],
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

    def _sorted_duties(self, office_id: str) -> list[dict[str, Any]]:
        rows = [d for d in self.duties.values() if d["officeId"] == office_id]
        rows.sort(
            key=lambda d: (
                d["dutyDate"],
                d["dutyTime"],
                d["studentName"].lower(),
            ),
            reverse=True,
        )
        return rows

    def _enrich_office(self, office: dict[str, Any]) -> dict[str, Any]:
        return {
            **office,
            "statusLabel": "Ochiq" if office["status"] == "ochiq" else office["status"],
        }

    def _enrich_duty(self, duty: dict[str, Any]) -> dict[str, Any]:
        shift = duty.get("shift") or "ertalab"
        return {
            **duty,
            "kindLabel": KIND_LABELS.get(duty["kind"], duty["kind"]),
            "statusLabel": STATUS_LABELS.get(duty["status"], duty["status"]),
            "shift": shift,
            "shiftLabel": SHIFT_LABELS.get(shift, shift),
            "isOpen": duty["status"] in {"rejalashtirilgan", "faol"},
            "isActive": duty["status"] == "faol",
            "isMorning": shift in MORNING_SHIFTS,
            "isDay": shift in ACTIVE_SHIFTS,
        }

    def add_duty(
        self,
        staff: dict[str, Any],
        office_id: str,
        student_name: str,
        class_name: str,
        duty_date: str,
        duty_time: str = "",
        kind: str = "kirish",
        shift: str = "ertalab",
        status: str = "rejalashtirilgan",
        detail: str = "",
        partner: str = "",
    ) -> dict[str, Any]:
        office = self.offices.get(office_id)
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Idora topilmadi yoki ruxsat yo‘q")

        clean_student = student_name.strip()
        clean_class = class_name.strip()
        clean_kind = kind.strip().lower()
        clean_shift = shift.strip().lower()
        clean_status = status.strip().lower()
        clean_detail = (detail or "").strip()
        clean_partner = (partner or "").strip()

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
                "Post: kirish / koridor / oshxona / hovli / kutubxona / boshqa"
            )
        if clean_shift not in SHIFTS:
            raise ValueError("Smena: ertalab / kunlik / kechki")
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: rejalashtirilgan / faol / bajarildi / ozgartirildi / bekor"
            )
        if len(clean_detail) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")
        if len(clean_partner) > 80:
            raise ValueError("Hamkor 80 belgidan oshmasin")

        clean_date = _norm_date(duty_date)
        clean_time = _norm_time(duty_time)

        for existing in self.duties.values():
            if (
                existing["officeId"] == office_id
                and existing["dutyDate"] == clean_date
                and existing["dutyTime"] == clean_time
                and existing["studentName"].lower() == clean_student.lower()
                and existing["kind"] == clean_kind
            ):
                raise ValueError("Shu o‘quvchi, sana, vaqt va post allaqachon bor")

        did = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": did,
            "officeId": office_id,
            "studentName": clean_student,
            "className": clean_class,
            "dutyDate": clean_date,
            "dutyTime": clean_time,
            "kind": clean_kind,
            "shift": clean_shift,
            "status": clean_status,
            "detail": clean_detail,
            "partner": clean_partner,
            "createdAt": now,
            "updatedAt": now,
        }
        self.duties[did] = row
        return self._enrich_duty(row)

    def set_duty_status(
        self,
        staff: dict[str, Any],
        duty_id: str,
        status: str,
    ) -> dict[str, Any]:
        duty = self.duties.get(duty_id)
        if not duty:
            raise ValueError("Navbat topilmadi")
        office = self.offices.get(duty["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: rejalashtirilgan / faol / bajarildi / ozgartirildi / bekor"
            )
        duty["status"] = clean_status
        duty["updatedAt"] = _now().isoformat()
        return self._enrich_duty(duty)

    def delete_duty(self, staff: dict[str, Any], duty_id: str) -> None:
        duty = self.duties.get(duty_id)
        if not duty:
            raise ValueError("Navbat topilmadi")
        office = self.offices.get(duty["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.duties[duty_id]

    def _kind_counts(self, duties: list[dict[str, Any]]) -> dict[str, int]:
        counts = {k: 0 for k in KINDS}
        for duty in duties:
            counts[duty["kind"]] = counts.get(duty["kind"], 0) + 1
        return counts

    def _status_counts(self, duties: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for duty in duties:
            counts[duty["status"]] = counts.get(duty["status"], 0) + 1
        return counts

    def _shift_counts(self, duties: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in SHIFTS}
        for duty in duties:
            shift = duty.get("shift") or "ertalab"
            counts[shift] = counts.get(shift, 0) + 1
        return counts

    def public_office_view(self, code: str) -> dict[str, Any] | None:
        office = self.office_by_code(code)
        if not office:
            return None
        person = self.staff.get(office.get("staffId", ""), {})
        duties = [self._enrich_duty(d) for d in self._sorted_duties(office["id"])]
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
            "duties": duties,
            "dutiesCount": len(duties),
            "openCount": sum(
                1 for d in duties if d["status"] in {"rejalashtirilgan", "faol"}
            ),
            "activeCount": sum(1 for d in duties if d["status"] == "faol"),
            "doneCount": sum(1 for d in duties if d["status"] == "bajarildi"),
            "cancelledCount": sum(1 for d in duties if d["status"] == "bekor"),
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "kindCounts": self._kind_counts(duties),
            "statusCounts": self._status_counts(duties),
            "shiftCounts": self._shift_counts(duties),
        }

    def staff_office(self, staff: dict[str, Any]) -> dict[str, Any]:
        offices = self.offices_for_staff(staff["id"])
        payload = []
        for office in offices:
            duties = [self._enrich_duty(d) for d in self._sorted_duties(office["id"])]
            enriched = self._enrich_office(office)
            payload.append(
                {
                    **enriched,
                    "duties": duties,
                    "dutiesCount": len(duties),
                    "openCount": sum(
                        1
                        for d in duties
                        if d["status"] in {"rejalashtirilgan", "faol"}
                    ),
                    "activeCount": sum(1 for d in duties if d["status"] == "faol"),
                    "doneCount": sum(1 for d in duties if d["status"] == "bajarildi"),
                    "cancelledCount": sum(1 for d in duties if d["status"] == "bekor"),
                    "kindCounts": self._kind_counts(duties),
                    "statusCounts": self._status_counts(duties),
                    "shiftCounts": self._shift_counts(duties),
                }
            )
        return {
            "staff": staff,
            "offices": payload,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "shifts": SHIFTS,
            "shiftLabels": SHIFT_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
