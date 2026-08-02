"""In-memory store for DARSLIK — maktab darsliklari."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


KINDS = [
    "berish",
    "qaytarish",
    "yetishmovchilik",
    "zararlangan",
    "buyurtma",
    "boshqa",
]

KIND_LABELS = {
    "berish": "Berish",
    "qaytarish": "Qaytarish",
    "yetishmovchilik": "Yetishmovchilik",
    "zararlangan": "Zararlangan",
    "buyurtma": "Buyurtma",
    "boshqa": "Boshqa",
}

STATUSES = [
    "yangi",
    "omborda",
    "berildi",
    "qaytarildi",
    "yetishmaydi",
]

STATUS_LABELS = {
    "yangi": "Yangi",
    "omborda": "Omborda",
    "berildi": "Berildi",
    "qaytarildi": "Qaytarildi",
    "yetishmaydi": "Yetishmaydi",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _norm_time(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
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


def _norm_date(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        raise ValueError("Sana YYYY-MM-DD formatida bo‘lsin")
    try:
        datetime.strptime(clean, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError("Sana YYYY-MM-DD formatida bo‘lsin") from exc
    return clean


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
            "name": "Zuhra Karimova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        office_id = str(uuid.uuid4())
        self.offices[office_id] = {
            "id": office_id,
            "name": "1-son maktab darsliklari",
            "school": "1-son maktab",
            "code": "7ADRSK",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "title": "Algebra 8-sinf",
                "kind": "berish",
                "applicant": "Karimova Dilnoza",
                "requestDate": "2026-08-05",
                "requestTime": "09:30",
                "className": "8-A",
                "status": "berildi",
                "detail": "1 dona, inventar №214",
            },
            {
                "title": "Ona tili 9-sinf",
                "kind": "berish",
                "applicant": "Alimov Sardor",
                "requestDate": "2026-08-06",
                "requestTime": "11:00",
                "className": "9-B",
                "status": "yangi",
                "detail": "Yangi o‘quv yili to‘plami",
            },
            {
                "title": "Tarix atlas",
                "kind": "qaytarish",
                "applicant": "Xasanova Nilufar",
                "requestDate": "2026-08-07",
                "requestTime": "14:15",
                "className": "7-A",
                "status": "qaytarildi",
                "detail": "Yil oxiri qaytarish",
            },
            {
                "title": "Fizika 10-sinf",
                "kind": "yetishmovchilik",
                "applicant": "Kutubxona",
                "requestDate": "2026-08-03",
                "requestTime": "10:00",
                "className": "10-A",
                "status": "yetishmaydi",
                "detail": "3 dona yetishmayapti",
            },
            {
                "title": "Kimyo ish daftari",
                "kind": "zararlangan",
                "applicant": "Sobirov Jamshid",
                "requestDate": "2026-08-12",
                "requestTime": "16:00",
                "className": "9-A",
                "status": "omborda",
                "detail": "Muqova yirtilgan",
            },
            {
                "title": "Ingliz tili lug‘ati",
                "kind": "buyurtma",
                "applicant": "Ota-ona qo‘mitasi",
                "requestDate": "2026-08-15",
                "requestTime": "12:30",
                "className": "7–9",
                "status": "omborda",
                "detail": "20 dona buyurtma",
            },
        ]
        for sample in samples:
            eid = str(uuid.uuid4())
            created = _now()
            self.entries[eid] = {
                "id": eid,
                "officeId": office_id,
                "title": sample["title"],
                "kind": sample["kind"],
                "applicant": sample["applicant"],
                "requestDate": sample["requestDate"],
                "requestTime": sample["requestTime"],
                "className": sample["className"],
                "status": sample["status"],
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
                e["requestDate"],
                e["requestTime"],
                e["title"].lower(),
            ),
        )
        return rows

    def _enrich_office(self, office: dict[str, Any]) -> dict[str, Any]:
        return {
            **office,
            "statusLabel": "Ochiq" if office["status"] == "ochiq" else office["status"],
        }

    def _enrich_entry(self, entry: dict[str, Any]) -> dict[str, Any]:
        kind = entry.get("kind") or "boshqa"
        status = entry.get("status") or "yangi"
        return {
            **entry,
            "kindLabel": KIND_LABELS.get(kind, kind),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isNew": status == "yangi",
            "isStock": status == "omborda",
            "isIssued": status == "berildi",
            "isReturned": status == "qaytarildi",
            "isMissing": status == "yetishmaydi",
            "isActive": status in ("yangi", "omborda", "berildi"),
        }

    def add_entry(
        self,
        staff: dict[str, Any],
        office_id: str,
        title: str,
        kind: str = "berish",
        applicant: str = "",
        request_date: str = "",
        request_time: str = "",
        class_name: str = "",
        status: str = "yangi",
        detail: str = "",
    ) -> dict[str, Any]:
        office = self.offices.get(office_id)
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Idora topilmadi yoki ruxsat yo‘q")

        clean_title = title.strip()
        clean_kind = kind.strip().lower()
        clean_applicant = (applicant or "").strip()
        clean_class = (class_name or "").strip()
        clean_status = status.strip().lower()
        clean_detail = (detail or "").strip()

        if len(clean_title) < 2:
            raise ValueError("Nomi juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Nomi 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: berish / qaytarish / yetishmovchilik / zararlangan / buyurtma / boshqa"
            )
        if len(clean_applicant) < 2:
            raise ValueError("Oluvchi ismi juda qisqa")
        if len(clean_applicant) > 120:
            raise ValueError("Oluvchi ismi 120 belgidan oshmasin")
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / omborda / berildi / qaytarildi / yetishmaydi"
            )
        if clean_class and len(clean_class) > 20:
            raise ValueError("Sinf 20 belgidan oshmasin")
        if len(clean_detail) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")

        clean_date = _norm_date(request_date)
        clean_time = _norm_time(request_time)

        for existing in self.entries.values():
            if (
                existing["officeId"] == office_id
                and existing["requestDate"] == clean_date
                and existing["requestTime"] == clean_time
                and existing["title"].lower() == clean_title.lower()
                and existing["className"].lower() == clean_class.lower()
            ):
                raise ValueError(
                    "Shu nom, sinf, sana va vaqt allaqachon bor"
                )

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "officeId": office_id,
            "title": clean_title,
            "kind": clean_kind,
            "applicant": clean_applicant,
            "requestDate": clean_date,
            "requestTime": clean_time,
            "className": clean_class,
            "status": clean_status,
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
            raise ValueError("Qayd topilmadi")
        office = self.offices.get(entry["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / omborda / berildi / qaytarildi / yetishmaydi"
            )
        entry["status"] = clean_status
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Qayd topilmadi")
        office = self.offices.get(entry["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.entries[entry_id]

    def _kind_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {k: 0 for k in KINDS}
        for entry in entries:
            counts[entry["kind"]] = counts.get(entry["kind"], 0) + 1
        return counts

    def _status_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for entry in entries:
            counts[entry["status"]] = counts.get(entry["status"], 0) + 1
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
            "newCount": sum(1 for e in entries if e["status"] == "yangi"),
            "stockCount": sum(1 for e in entries if e["status"] == "omborda"),
            "issuedCount": sum(1 for e in entries if e["status"] == "berildi"),
            "returnedCount": sum(
                1 for e in entries if e["status"] == "qaytarildi"
            ),
            "missingCount": sum(
                1 for e in entries if e["status"] == "yetishmaydi"
            ),
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "kindCounts": self._kind_counts(entries),
            "statusCounts": self._status_counts(entries),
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
                    "newCount": sum(
                        1 for e in entries if e["status"] == "yangi"
                    ),
                    "stockCount": sum(
                        1 for e in entries if e["status"] == "omborda"
                    ),
                    "issuedCount": sum(
                        1 for e in entries if e["status"] == "berildi"
                    ),
                    "returnedCount": sum(
                        1 for e in entries if e["status"] == "qaytarildi"
                    ),
                    "missingCount": sum(
                        1 for e in entries if e["status"] == "yetishmaydi"
                    ),
                    "kindCounts": self._kind_counts(entries),
                    "statusCounts": self._status_counts(entries),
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
