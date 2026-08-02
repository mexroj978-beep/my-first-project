"""In-memory store for RUXSAT — maktab ruxsatnomalari."""

from __future__ import annotations

import secrets
import uuid
from datetime import date, datetime, timezone
from typing import Any


REASONS = ["erta_chiqish", "tibbiy", "oilaviy", "musobaqa", "boshqa"]

REASON_LABELS = {
    "erta_chiqish": "Erta chiqish",
    "tibbiy": "Tibbiy",
    "oilaviy": "Oilaviy",
    "musobaqa": "Musobaqa / tadbir",
    "boshqa": "Boshqa",
}

STATUSES = ["kutilmoqda", "tasdiqlangan", "rad_etilgan", "bajarildi"]

STATUS_LABELS = {
    "kutilmoqda": "Kutilmoqda",
    "tasdiqlangan": "Tasdiqlangan",
    "rad_etilgan": "Rad etilgan",
    "bajarildi": "Bajarildi",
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
        self.permits: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> staff_id
        self._seed()

    def _seed(self) -> None:
        staff_id = str(uuid.uuid4())
        self.staff[staff_id] = {
            "id": staff_id,
            "name": "Nodira Saidova",
            "phone": "+998901112233",
            "createdAt": _now().isoformat(),
        }
        office_id = str(uuid.uuid4())
        self.offices[office_id] = {
            "id": office_id,
            "name": "1-son maktab ruxsatlari",
            "school": "1-son maktab",
            "code": "7ARXST",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "studentName": "Aziza Karimova",
                "className": "7-A",
                "leaveDate": "2026-08-02",
                "leaveTime": "11:30",
                "reason": "tibbiy",
                "status": "tasdiqlangan",
                "note": "Stomatolog qabuliga",
                "parentPhone": "+998901234567",
            },
            {
                "studentName": "Jasur Aliyev",
                "className": "8-B",
                "leaveDate": "2026-08-02",
                "leaveTime": "13:00",
                "reason": "erta_chiqish",
                "status": "kutilmoqda",
                "note": "Ota olib ketadi",
                "parentPhone": "+998909876543",
            },
            {
                "studentName": "Madina Yusupova",
                "className": "9-A",
                "leaveDate": "2026-08-03",
                "leaveTime": "10:00",
                "reason": "musobaqa",
                "status": "tasdiqlangan",
                "note": "Viloyat olimpiadasi",
                "parentPhone": "",
            },
            {
                "studentName": "Sardor Toshmatov",
                "className": "6-V",
                "leaveDate": "2026-07-30",
                "leaveTime": "12:15",
                "reason": "oilaviy",
                "status": "bajarildi",
                "note": "Oilaviy tadbir",
                "parentPhone": "+998933334455",
            },
            {
                "studentName": "Dilshod Rahimov",
                "className": "10-A",
                "leaveDate": "2026-07-29",
                "leaveTime": "14:00",
                "reason": "boshqa",
                "status": "rad_etilgan",
                "note": "Sabab tasdiqlanmadi",
                "parentPhone": "",
            },
        ]
        for sample in samples:
            pid = str(uuid.uuid4())
            created = _now()
            self.permits[pid] = {
                "id": pid,
                "officeId": office_id,
                "studentName": sample["studentName"],
                "className": sample["className"],
                "leaveDate": sample["leaveDate"],
                "leaveTime": sample["leaveTime"],
                "reason": sample["reason"],
                "status": sample["status"],
                "note": sample["note"],
                "parentPhone": sample["parentPhone"],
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

    def _sorted_permits(self, office_id: str) -> list[dict[str, Any]]:
        rows = [p for p in self.permits.values() if p["officeId"] == office_id]
        rows.sort(
            key=lambda p: (
                p["leaveDate"],
                p["leaveTime"],
                p["studentName"].lower(),
            ),
            reverse=True,
        )
        return rows

    def _enrich_office(self, office: dict[str, Any]) -> dict[str, Any]:
        return {
            **office,
            "statusLabel": "Ochiq" if office["status"] == "ochiq" else office["status"],
        }

    def _enrich_permit(self, permit: dict[str, Any]) -> dict[str, Any]:
        return {
            **permit,
            "reasonLabel": REASON_LABELS.get(permit["reason"], permit["reason"]),
            "statusLabel": STATUS_LABELS.get(permit["status"], permit["status"]),
            "isPending": permit["status"] == "kutilmoqda",
            "isApproved": permit["status"] == "tasdiqlangan",
        }

    def add_permit(
        self,
        staff: dict[str, Any],
        office_id: str,
        student_name: str,
        class_name: str,
        leave_date: str,
        leave_time: str = "",
        reason: str = "erta_chiqish",
        status: str = "kutilmoqda",
        note: str = "",
        parent_phone: str = "",
    ) -> dict[str, Any]:
        office = self.offices.get(office_id)
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Idora topilmadi yoki ruxsat yo‘q")

        clean_student = student_name.strip()
        clean_class = class_name.strip()
        clean_reason = reason.strip().lower()
        clean_status = status.strip().lower()
        clean_note = (note or "").strip()
        clean_phone = (parent_phone or "").strip()

        if len(clean_student) < 2:
            raise ValueError("O‘quvchi ismi juda qisqa")
        if len(clean_student) > 80:
            raise ValueError("O‘quvchi ismi 80 belgidan oshmasin")
        if len(clean_class) < 1:
            raise ValueError("Sinf ko‘rsatilishi shart")
        if len(clean_class) > 20:
            raise ValueError("Sinf 20 belgidan oshmasin")
        if clean_reason not in REASONS:
            raise ValueError(
                "Sabab: erta_chiqish / tibbiy / oilaviy / musobaqa / boshqa"
            )
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: kutilmoqda / tasdiqlangan / rad_etilgan / bajarildi"
            )
        if len(clean_note) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")
        if len(clean_phone) > 20:
            raise ValueError("Telefon 20 belgidan oshmasin")

        clean_date = _norm_date(leave_date)
        clean_time = _norm_time(leave_time)

        for existing in self.permits.values():
            if (
                existing["officeId"] == office_id
                and existing["leaveDate"] == clean_date
                and existing["leaveTime"] == clean_time
                and existing["studentName"].lower() == clean_student.lower()
            ):
                raise ValueError("Shu o‘quvchi, sana va vaqt allaqachon bor")

        pid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": pid,
            "officeId": office_id,
            "studentName": clean_student,
            "className": clean_class,
            "leaveDate": clean_date,
            "leaveTime": clean_time,
            "reason": clean_reason,
            "status": clean_status,
            "note": clean_note,
            "parentPhone": clean_phone,
            "createdAt": now,
            "updatedAt": now,
        }
        self.permits[pid] = row
        return self._enrich_permit(row)

    def set_permit_status(
        self,
        staff: dict[str, Any],
        permit_id: str,
        status: str,
    ) -> dict[str, Any]:
        permit = self.permits.get(permit_id)
        if not permit:
            raise ValueError("Ruxsatnoma topilmadi")
        office = self.offices.get(permit["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: kutilmoqda / tasdiqlangan / rad_etilgan / bajarildi"
            )
        permit["status"] = clean_status
        permit["updatedAt"] = _now().isoformat()
        return self._enrich_permit(permit)

    def delete_permit(self, staff: dict[str, Any], permit_id: str) -> None:
        permit = self.permits.get(permit_id)
        if not permit:
            raise ValueError("Ruxsatnoma topilmadi")
        office = self.offices.get(permit["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.permits[permit_id]

    def _reason_counts(self, permits: list[dict[str, Any]]) -> dict[str, int]:
        counts = {r: 0 for r in REASONS}
        for permit in permits:
            counts[permit["reason"]] = counts.get(permit["reason"], 0) + 1
        return counts

    def _status_counts(self, permits: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for permit in permits:
            counts[permit["status"]] = counts.get(permit["status"], 0) + 1
        return counts

    def public_office_view(self, code: str) -> dict[str, Any] | None:
        office = self.office_by_code(code)
        if not office:
            return None
        person = self.staff.get(office.get("staffId", ""), {})
        permits = [self._enrich_permit(p) for p in self._sorted_permits(office["id"])]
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
            "permits": permits,
            "permitsCount": len(permits),
            "pendingCount": sum(1 for p in permits if p["status"] == "kutilmoqda"),
            "approvedCount": sum(
                1 for p in permits if p["status"] == "tasdiqlangan"
            ),
            "doneCount": sum(1 for p in permits if p["status"] == "bajarildi"),
            "rejectedCount": sum(
                1 for p in permits if p["status"] == "rad_etilgan"
            ),
            "reasons": REASONS,
            "reasonLabels": REASON_LABELS,
            "reasonCounts": self._reason_counts(permits),
            "statusCounts": self._status_counts(permits),
        }

    def staff_office(self, staff: dict[str, Any]) -> dict[str, Any]:
        offices = self.offices_for_staff(staff["id"])
        payload = []
        for office in offices:
            permits = [
                self._enrich_permit(p) for p in self._sorted_permits(office["id"])
            ]
            enriched = self._enrich_office(office)
            payload.append(
                {
                    **enriched,
                    "permits": permits,
                    "permitsCount": len(permits),
                    "pendingCount": sum(
                        1 for p in permits if p["status"] == "kutilmoqda"
                    ),
                    "approvedCount": sum(
                        1 for p in permits if p["status"] == "tasdiqlangan"
                    ),
                    "doneCount": sum(
                        1 for p in permits if p["status"] == "bajarildi"
                    ),
                    "rejectedCount": sum(
                        1 for p in permits if p["status"] == "rad_etilgan"
                    ),
                    "reasonCounts": self._reason_counts(permits),
                    "statusCounts": self._status_counts(permits),
                }
            )
        return {
            "staff": staff,
            "offices": payload,
            "reasons": REASONS,
            "reasonLabels": REASON_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
