"""In-memory store for TRANSPORT — maktab transporti."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


KINDS = [
    "marshrut",
    "olib_ketish",
    "qaytarish",
    "ekskursiya",
    "sport",
    "boshqa",
]

KIND_LABELS = {
    "marshrut": "Kundalik marshrut",
    "olib_ketish": "Olib ketish",
    "qaytarish": "Uyga qaytarish",
    "ekskursiya": "Ekskursiya",
    "sport": "Sport tashish",
    "boshqa": "Boshqa",
}

STATUSES = [
    "reja",
    "tayyor",
    "yolda",
    "yetkazildi",
    "kechikish",
    "yakun",
    "bekor",
]

STATUS_LABELS = {
    "reja": "Reja",
    "tayyor": "Tayyor",
    "yolda": "Yo‘lda",
    "yetkazildi": "Yetkazildi",
    "kechikish": "Kechikish",
    "yakun": "Yakun",
    "bekor": "Bekor",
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
            "name": "Jasur Karimov",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        office_id = str(uuid.uuid4())
        self.offices[office_id] = {
            "id": office_id,
            "name": "1-son maktab transporti",
            "school": "1-son maktab",
            "code": "7ATRSP",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "title": "A marshrut · ertalab",
                "kind": "marshrut",
                "applicant": "Haydovchi · O. Tursunov",
                "requestDate": "2026-08-05",
                "requestTime": "07:15",
                "className": "Avtobus 12",
                "status": "yolda",
                "detail": "Chorsu → maktab, 28 o‘quvchi",
            },
            {
                "title": "B marshrut · uyga",
                "kind": "qaytarish",
                "applicant": "Haydovchi · D. Aliyev",
                "requestDate": "2026-08-05",
                "requestTime": "15:40",
                "className": "Avtobus 07",
                "status": "tayyor",
                "detail": "Maktab → Yunusobod",
            },
            {
                "title": "5-A olib ketish",
                "kind": "olib_ketish",
                "applicant": "Ota · R. Saidov",
                "requestDate": "2026-08-05",
                "requestTime": "12:30",
                "className": "Mini 03",
                "status": "yetkazildi",
                "detail": "Stomatologiya uchrashuvi",
            },
            {
                "title": "Muzey ekskursiyasi",
                "kind": "ekskursiya",
                "applicant": "Tarbiyachi · N. Yusupova",
                "requestDate": "2026-08-08",
                "requestTime": "09:00",
                "className": "Avtobus 12",
                "status": "reja",
                "detail": "7–8 sinflar, 42 o‘quvchi",
            },
            {
                "title": "Futbol turniri",
                "kind": "sport",
                "applicant": "Jismoniy · B. Hasanov",
                "requestDate": "2026-08-06",
                "requestTime": "14:00",
                "className": "Avtobus 05",
                "status": "kechikish",
                "detail": "Stadion yo‘lida tirbandlik",
            },
            {
                "title": "A marshrut · kechki",
                "kind": "marshrut",
                "applicant": "Haydovchi · O. Tursunov",
                "requestDate": "2026-08-04",
                "requestTime": "16:10",
                "className": "Avtobus 12",
                "status": "yakun",
                "detail": "Barcha to‘xtashlar yakunlandi",
            },
            {
                "title": "Zaxira avtobus",
                "kind": "boshqa",
                "applicant": "Dispetcher · J. Karimov",
                "requestDate": "2026-08-03",
                "requestTime": "08:00",
                "className": "Avtobus 99",
                "status": "bekor",
                "detail": "Texnik nosozlik",
            },
        ]
        for sample in samples:
            eid = str(uuid.uuid4())
            now = _now().isoformat()
            self.entries[eid] = {
                "id": eid,
                "officeId": office_id,
                **sample,
                "createdAt": now,
                "updatedAt": now,
            }

    def register_staff(self, name: str, phone: str) -> dict[str, Any]:
        clean_name = name.strip()
        clean_phone = phone.strip()
        if len(clean_name) < 2:
            raise ValueError("Ism juda qisqa")
        sid = str(uuid.uuid4())
        self.staff[sid] = {
            "id": sid,
            "name": clean_name,
            "phone": clean_phone,
            "createdAt": _now().isoformat(),
        }
        token = secrets.token_urlsafe(24)
        self.tokens[token] = sid
        return {"token": token, "staff": self.staff[sid]}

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
        clean_name = name.strip()
        clean_school = school.strip()
        clean_term = (term or "").strip()
        if len(clean_name) < 2 or len(clean_school) < 2:
            raise ValueError("Park va maktab nomi kerak")
        oid = str(uuid.uuid4())
        code = _code()
        while self.office_by_code(code):
            code = _code()
        row = {
            "id": oid,
            "name": clean_name,
            "school": clean_school,
            "code": code,
            "term": clean_term,
            "status": "ochiq",
            "staffId": staff["id"],
            "createdAt": _now().isoformat(),
        }
        self.offices[oid] = row
        return self._enrich_office(row)

    def offices_for_staff(self, staff_id: str) -> list[dict[str, Any]]:
        return [
            o for o in self.offices.values() if o["staffId"] == staff_id
        ]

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
            reverse=True,
        )
        return rows

    def _enrich_office(self, office: dict[str, Any]) -> dict[str, Any]:
        return {
            **office,
            "statusLabel": "Ochiq" if office["status"] == "ochiq" else office["status"],
        }

    def _enrich_entry(self, entry: dict[str, Any]) -> dict[str, Any]:
        kind = entry.get("kind") or "marshrut"
        status = entry.get("status") or "reja"
        return {
            **entry,
            "kindLabel": KIND_LABELS.get(kind, kind),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isPlanned": status == "reja",
            "isReady": status == "tayyor",
            "isEnRoute": status == "yolda",
            "isDelivered": status == "yetkazildi",
            "isDelayed": status == "kechikish",
            "isDone": status == "yakun",
            "isCancelled": status == "bekor",
            "isLive": status in (
                "reja",
                "tayyor",
                "yolda",
                "yetkazildi",
                "kechikish",
            ),
        }

    def add_entry(
        self,
        staff: dict[str, Any],
        office_id: str,
        title: str,
        kind: str = "marshrut",
        applicant: str = "",
        request_date: str = "",
        request_time: str = "",
        class_name: str = "",
        status: str = "reja",
        detail: str = "",
    ) -> dict[str, Any]:
        office = self.offices.get(office_id)
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Transport parki topilmadi yoki ruxsat yo‘q")

        clean_title = title.strip()
        clean_kind = kind.strip().lower()
        clean_applicant = (applicant or "").strip()
        clean_class = (class_name or "").strip()
        clean_status = status.strip().lower()
        clean_detail = (detail or "").strip()

        if len(clean_title) < 2:
            raise ValueError("Safar nomi juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Safar nomi 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: marshrut / olib_ketish / qaytarish / "
                "ekskursiya / sport / boshqa"
            )
        if len(clean_applicant) < 1:
            raise ValueError("Haydovchi yoki mas’ul kerak")
        if len(clean_applicant) > 120:
            raise ValueError("Mas’ul 120 belgidan oshmasin")
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: reja / tayyor / yolda / "
                "yetkazildi / kechikish / yakun / bekor"
            )
        if clean_class and len(clean_class) > 20:
            raise ValueError("Transport 20 belgidan oshmasin")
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
                and existing["applicant"].lower() == clean_applicant.lower()
            ):
                raise ValueError(
                    "Shu sana, vaqt, safar, transport va mas’ul allaqachon bor"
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
            raise ValueError("Yozuv topilmadi")
        office = self.offices.get(entry["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: reja / tayyor / yolda / "
                "yetkazildi / kechikish / yakun / bekor"
            )
        entry["status"] = clean_status
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Yozuv topilmadi")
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

    def _counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        return {
            "entriesCount": len(entries),
            "plannedCount": sum(
                1 for e in entries if e["status"] == "reja"
            ),
            "readyCount": sum(
                1 for e in entries if e["status"] == "tayyor"
            ),
            "enRouteCount": sum(
                1 for e in entries if e["status"] == "yolda"
            ),
            "deliveredCount": sum(
                1 for e in entries if e["status"] == "yetkazildi"
            ),
            "delayedCount": sum(
                1 for e in entries if e["status"] == "kechikish"
            ),
            "doneCount": sum(1 for e in entries if e["status"] == "yakun"),
            "cancelledCount": sum(1 for e in entries if e["status"] == "bekor"),
        }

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
            **self._counts(entries),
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
                    **self._counts(entries),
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
