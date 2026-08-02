"""In-memory store for QONGIROQ — maktab qo‘ng‘iroq jadvali."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


KINDS = [
    "dars_boshlandi",
    "tanaffus",
    "dars_tugadi",
    "tushlik",
    "uyga",
    "maxsus",
]

KIND_LABELS = {
    "dars_boshlandi": "Dars boshlanishi",
    "tanaffus": "Tanaffus",
    "dars_tugadi": "Dars tugashi",
    "tushlik": "Tushlik",
    "uyga": "Uyga chiqish",
    "maxsus": "Maxsus",
}

WEEKDAYS = [
    "har_kun",
    "dushanba",
    "seshanba",
    "chorshanba",
    "payshanba",
    "juma",
    "shanba",
]

WEEKDAY_LABELS = {
    "har_kun": "Har kun",
    "dushanba": "Dushanba",
    "seshanba": "Seshanba",
    "chorshanba": "Chorshanba",
    "payshanba": "Payshanba",
    "juma": "Juma",
    "shanba": "Shanba",
}

WEEKDAY_ORDER = {day: idx for idx, day in enumerate(WEEKDAYS)}

STATUSES = ["faol", "vaqtincha", "bekor"]

STATUS_LABELS = {
    "faol": "Faol",
    "vaqtincha": "Vaqtincha",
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
            "name": "Dilnoza Karimova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        office_id = str(uuid.uuid4())
        self.offices[office_id] = {
            "id": office_id,
            "name": "1-son maktab qo‘ng‘iroq idorasi",
            "school": "1-son maktab",
            "code": "7AQNGR",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "title": "1-dars boshlanishi",
                "kind": "dars_boshlandi",
                "weekday": "har_kun",
                "bellTime": "08:00",
                "periodNo": "1",
                "status": "faol",
                "detail": "Asosiy smena",
            },
            {
                "title": "1-dars tugashi",
                "kind": "dars_tugadi",
                "weekday": "har_kun",
                "bellTime": "08:45",
                "periodNo": "1",
                "status": "faol",
                "detail": "",
            },
            {
                "title": "Kichik tanaffus",
                "kind": "tanaffus",
                "weekday": "har_kun",
                "bellTime": "08:45",
                "periodNo": "",
                "status": "faol",
                "detail": "10 daqiqa",
            },
            {
                "title": "Tushlik tanaffusi",
                "kind": "tushlik",
                "weekday": "har_kun",
                "bellTime": "12:10",
                "periodNo": "",
                "status": "faol",
                "detail": "Oshxona ochiq",
            },
            {
                "title": "Uyga chiqish",
                "kind": "uyga",
                "weekday": "har_kun",
                "bellTime": "14:30",
                "periodNo": "",
                "status": "faol",
                "detail": "Asosiy smena yakuni",
            },
            {
                "title": "Juma qisqa kun",
                "kind": "maxsus",
                "weekday": "juma",
                "bellTime": "13:40",
                "periodNo": "",
                "status": "vaqtincha",
                "detail": "Juma uchun erta yakun",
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
                "weekday": sample["weekday"],
                "bellTime": sample["bellTime"],
                "periodNo": sample["periodNo"],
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
                WEEKDAY_ORDER.get(e["weekday"], 99),
                e["bellTime"],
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
        kind = entry.get("kind") or "maxsus"
        weekday = entry.get("weekday") or "har_kun"
        return {
            **entry,
            "kindLabel": KIND_LABELS.get(kind, kind),
            "weekdayLabel": WEEKDAY_LABELS.get(weekday, weekday),
            "statusLabel": STATUS_LABELS.get(entry["status"], entry["status"]),
            "isActive": entry["status"] == "faol",
            "isTemp": entry["status"] == "vaqtincha",
            "isCancelled": entry["status"] == "bekor",
            "isDaily": weekday == "har_kun",
            "isSpecial": kind == "maxsus",
        }

    def add_entry(
        self,
        staff: dict[str, Any],
        office_id: str,
        title: str,
        kind: str = "dars_boshlandi",
        weekday: str = "har_kun",
        bell_time: str = "",
        period_no: str = "",
        status: str = "faol",
        detail: str = "",
    ) -> dict[str, Any]:
        office = self.offices.get(office_id)
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Idora topilmadi yoki ruxsat yo‘q")

        clean_title = title.strip()
        clean_kind = kind.strip().lower()
        clean_weekday = weekday.strip().lower()
        clean_status = status.strip().lower()
        clean_period = (period_no or "").strip()
        clean_detail = (detail or "").strip()

        if len(clean_title) < 2:
            raise ValueError("Qo‘ng‘iroq nomi juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Qo‘ng‘iroq nomi 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: dars_boshlandi / tanaffus / dars_tugadi / "
                "tushlik / uyga / maxsus"
            )
        if clean_weekday not in WEEKDAYS:
            raise ValueError(
                "Kun: har_kun / dushanba / seshanba / chorshanba / "
                "payshanba / juma / shanba"
            )
        if clean_status not in STATUSES:
            raise ValueError("Holat: faol / vaqtincha / bekor")
        if clean_period and (len(clean_period) > 10 or not clean_period.isalnum()):
            raise ValueError("Dars raqami 10 belgidan oshmasin")
        if len(clean_detail) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")

        clean_time = _norm_time(bell_time)

        for existing in self.entries.values():
            if (
                existing["officeId"] == office_id
                and existing["weekday"] == clean_weekday
                and existing["bellTime"] == clean_time
                and existing["kind"] == clean_kind
                and existing["title"].lower() == clean_title.lower()
            ):
                raise ValueError(
                    "Shu nom, tur, kun va vaqt allaqachon bor"
                )

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "officeId": office_id,
            "title": clean_title,
            "kind": clean_kind,
            "weekday": clean_weekday,
            "bellTime": clean_time,
            "periodNo": clean_period,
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
            raise ValueError("Qo‘ng‘iroq topilmadi")
        office = self.offices.get(entry["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError("Holat: faol / vaqtincha / bekor")
        entry["status"] = clean_status
        entry["updatedAt"] = _now().isoformat()
        return self._enrich_entry(entry)

    def delete_entry(self, staff: dict[str, Any], entry_id: str) -> None:
        entry = self.entries.get(entry_id)
        if not entry:
            raise ValueError("Qo‘ng‘iroq topilmadi")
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

    def _weekday_counts(self, entries: list[dict[str, Any]]) -> dict[str, int]:
        counts = {day: 0 for day in WEEKDAYS}
        for entry in entries:
            day = entry.get("weekday") or "har_kun"
            counts[day] = counts.get(day, 0) + 1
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
            "activeCount": sum(1 for e in entries if e["status"] == "faol"),
            "tempCount": sum(1 for e in entries if e["status"] == "vaqtincha"),
            "cancelledCount": sum(1 for e in entries if e["status"] == "bekor"),
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "kindCounts": self._kind_counts(entries),
            "statusCounts": self._status_counts(entries),
            "weekdayCounts": self._weekday_counts(entries),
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
                    "activeCount": sum(
                        1 for e in entries if e["status"] == "faol"
                    ),
                    "tempCount": sum(
                        1 for e in entries if e["status"] == "vaqtincha"
                    ),
                    "cancelledCount": sum(
                        1 for e in entries if e["status"] == "bekor"
                    ),
                    "kindCounts": self._kind_counts(entries),
                    "statusCounts": self._status_counts(entries),
                    "weekdayCounts": self._weekday_counts(entries),
                }
            )
        return {
            "staff": staff,
            "offices": payload,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "weekdays": WEEKDAYS,
            "weekdayLabels": WEEKDAY_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
