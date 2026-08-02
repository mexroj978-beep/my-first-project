"""In-memory store for KASB — maktab kasbiy yo‘naltirish."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


KINDS = [
    "uchrashuv",
    "seminar",
    "yarmarka",
    "universitet",
    "amaliyot",
    "boshqa",
]

KIND_LABELS = {
    "uchrashuv": "Uchrashuv",
    "seminar": "Seminar",
    "yarmarka": "Yarmarka",
    "universitet": "Universitet",
    "amaliyot": "Amaliyot",
    "boshqa": "Boshqa",
}

STATUSES = [
    "reja",
    "tasdiqlangan",
    "otkazildi",
    "qoldirildi",
    "bekor",
]

STATUS_LABELS = {
    "reja": "Reja",
    "tasdiqlangan": "Tasdiqlangan",
    "otkazildi": "O‘tkazildi",
    "qoldirildi": "Qoldirildi",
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
            "name": "Zarina Abdullayeva",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        office_id = str(uuid.uuid4())
        self.offices[office_id] = {
            "id": office_id,
            "name": "1-son maktab kasb markazi",
            "school": "1-son maktab",
            "code": "7AKASB",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "title": "IT mutaxassisi bilan suhbat",
                "kind": "uchrashuv",
                "guide": "Aziz Karimov",
                "sessionDate": "2026-08-05",
                "sessionTime": "14:00",
                "className": "10-A",
                "status": "tasdiqlangan",
                "detail": "Akt zal",
            },
            {
                "title": "Tibbiyot kasblari seminari",
                "kind": "seminar",
                "guide": "Dr. Dilnoza Ismoilova",
                "sessionDate": "2026-08-07",
                "sessionTime": "15:30",
                "className": "11-B",
                "status": "reja",
                "detail": "Biologiya xonasi",
            },
            {
                "title": "Kasb yarmarkasi 2026",
                "kind": "yarmarka",
                "guide": "Karyera markazi",
                "sessionDate": "2026-08-08",
                "sessionTime": "11:00",
                "className": "9–11",
                "status": "tasdiqlangan",
                "detail": "Sport zal",
            },
            {
                "title": "TATU ochiq kuni",
                "kind": "universitet",
                "guide": "TATU vakili",
                "sessionDate": "2026-08-03",
                "sessionTime": "10:00",
                "className": "11-A",
                "status": "otkazildi",
                "detail": "Universitet binosi",
            },
            {
                "title": "Bank amaliyoti tanishuvi",
                "kind": "amaliyot",
                "guide": "Xalq banki HR",
                "sessionDate": "2026-08-12",
                "sessionTime": "16:00",
                "className": "11-A",
                "status": "qoldirildi",
                "detail": "Ofisga tashrif",
            },
            {
                "title": "Dizayn studiyasi tashrifi",
                "kind": "boshqa",
                "guide": "Studio Nova",
                "sessionDate": "2026-08-15",
                "sessionTime": "13:00",
                "className": "10-B",
                "status": "bekor",
                "detail": "Tashkilotchi yo‘q",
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
                "guide": sample["guide"],
                "sessionDate": sample["sessionDate"],
                "sessionTime": sample["sessionTime"],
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
                e["sessionDate"],
                e["sessionTime"],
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
        status = entry.get("status") or "reja"
        return {
            **entry,
            "kindLabel": KIND_LABELS.get(kind, kind),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isPlanned": status == "reja",
            "isConfirmed": status == "tasdiqlangan",
            "isHeld": status == "otkazildi",
            "isPostponed": status == "qoldirildi",
            "isCancelled": status == "bekor",
            "isUpcoming": status in ("reja", "tasdiqlangan"),
        }

    def add_entry(
        self,
        staff: dict[str, Any],
        office_id: str,
        title: str,
        kind: str = "uchrashuv",
        guide: str = "",
        session_date: str = "",
        session_time: str = "",
        class_name: str = "",
        status: str = "reja",
        detail: str = "",
    ) -> dict[str, Any]:
        office = self.offices.get(office_id)
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Idora topilmadi yoki ruxsat yo‘q")

        clean_title = title.strip()
        clean_kind = kind.strip().lower()
        clean_guide = (guide or "").strip()
        clean_class = (class_name or "").strip()
        clean_status = status.strip().lower()
        clean_detail = (detail or "").strip()

        if len(clean_title) < 2:
            raise ValueError("Nomi juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Nomi 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: uchrashuv / seminar / yarmarka / universitet / amaliyot / boshqa"
            )
        if len(clean_guide) < 2:
            raise ValueError("Yo‘naltiruvchi ismi juda qisqa")
        if len(clean_guide) > 120:
            raise ValueError("Yo‘naltiruvchi ismi 120 belgidan oshmasin")
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: reja / tasdiqlangan / otkazildi / qoldirildi / bekor"
            )
        if clean_class and len(clean_class) > 20:
            raise ValueError("Sinf 20 belgidan oshmasin")
        if len(clean_detail) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")

        clean_date = _norm_date(session_date)
        clean_time = _norm_time(session_time)

        for existing in self.entries.values():
            if (
                existing["officeId"] == office_id
                and existing["sessionDate"] == clean_date
                and existing["sessionTime"] == clean_time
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
            "guide": clean_guide,
            "sessionDate": clean_date,
            "sessionTime": clean_time,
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
            raise ValueError("Tadbir topilmadi")
        office = self.offices.get(entry["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: reja / tasdiqlangan / otkazildi / qoldirildi / bekor"
            )
        entry["status"] = clean_status
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Tadbir topilmadi")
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
            "plannedCount": sum(1 for e in entries if e["status"] == "reja"),
            "confirmedCount": sum(
                1 for e in entries if e["status"] == "tasdiqlangan"
            ),
            "heldCount": sum(1 for e in entries if e["status"] == "otkazildi"),
            "postponedCount": sum(
                1 for e in entries if e["status"] == "qoldirildi"
            ),
            "cancelledCount": sum(1 for e in entries if e["status"] == "bekor"),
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
                    "plannedCount": sum(
                        1 for e in entries if e["status"] == "reja"
                    ),
                    "confirmedCount": sum(
                        1 for e in entries if e["status"] == "tasdiqlangan"
                    ),
                    "heldCount": sum(
                        1 for e in entries if e["status"] == "otkazildi"
                    ),
                    "postponedCount": sum(
                        1 for e in entries if e["status"] == "qoldirildi"
                    ),
                    "cancelledCount": sum(
                        1 for e in entries if e["status"] == "bekor"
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
