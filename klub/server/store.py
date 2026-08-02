"""In-memory store for KLUB — maktab to‘garaklari."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


CATEGORIES = ["sport", "fan", "sanat", "til", "texnika"]

CATEGORY_LABELS = {
    "sport": "Sport",
    "fan": "Fan",
    "sanat": "San’at",
    "til": "Til",
    "texnika": "Texnika",
}

DAYS = [
    "dushanba",
    "seshanba",
    "chorshanba",
    "payshanba",
    "juma",
    "shanba",
]

DAY_LABELS = {
    "dushanba": "Dushanba",
    "seshanba": "Seshanba",
    "chorshanba": "Chorshanba",
    "payshanba": "Payshanba",
    "juma": "Juma",
    "shanba": "Shanba",
}

STATUSES = ["ochiq", "yopiq"]

STATUS_LABELS = {
    "ochiq": "Ochiq",
    "yopiq": "Yopiq",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _parse_time(value: str) -> tuple[int, int]:
    parts = value.strip().split(":")
    if len(parts) != 2:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
    hour_s, minute_s = parts
    if not (hour_s.isdigit() and minute_s.isdigit()):
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
    hour, minute = int(hour_s), int(minute_s)
    if hour < 0 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
    return hour, minute


def _norm_time(value: str) -> str:
    hour, minute = _parse_time(value)
    return f"{hour:02d}:{minute:02d}"


class Store:
    def __init__(self) -> None:
        self.coordinators: dict[str, dict[str, Any]] = {}
        self.catalogs: dict[str, dict[str, Any]] = {}
        self.clubs: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> coordinator_id
        self._seed()

    def _seed(self) -> None:
        coordinator_id = str(uuid.uuid4())
        self.coordinators[coordinator_id] = {
            "id": coordinator_id,
            "name": "Dilnoza Rahimova",
            "phone": "+998901112233",
            "createdAt": _now().isoformat(),
        }
        catalog_id = str(uuid.uuid4())
        self.catalogs[catalog_id] = {
            "id": catalog_id,
            "name": "1-son maktab to‘garaklari",
            "school": "1-son maktab",
            "code": "7AKLUB",
            "season": "2025–2026",
            "status": "ochiq",
            "coordinatorId": coordinator_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "title": "Futbol",
                "category": "sport",
                "day": "seshanba",
                "meetTime": "15:30",
                "room": "Stadion",
                "teacher": "A. Karimov",
                "capacity": 20,
                "status": "ochiq",
                "note": "5–9-sinflar",
            },
            {
                "title": "Robototexnika",
                "category": "texnika",
                "day": "chorshanba",
                "meetTime": "15:00",
                "room": "Kabinet 12",
                "teacher": "S. Usmonova",
                "capacity": 12,
                "status": "ochiq",
                "note": "Noutbuk olib kelish",
            },
            {
                "title": "Ingliz klubi",
                "category": "til",
                "day": "payshanba",
                "meetTime": "14:45",
                "room": "Kabinet 8",
                "teacher": "M. Brown",
                "capacity": 15,
                "status": "ochiq",
                "note": "",
            },
            {
                "title": "Rassomlik",
                "category": "sanat",
                "day": "juma",
                "meetTime": "15:15",
                "room": "San’at xonasi",
                "teacher": "N. Alieva",
                "capacity": 16,
                "status": "ochiq",
                "note": "Bo‘yoq to‘plami kerak",
            },
            {
                "title": "Kimyo olimpiadasi",
                "category": "fan",
                "day": "dushanba",
                "meetTime": "16:00",
                "room": "Laboratoriya",
                "teacher": "B. Toshmatov",
                "capacity": 10,
                "status": "yopiq",
                "note": "Joylar to‘ldi",
            },
        ]
        for sample in samples:
            cid = str(uuid.uuid4())
            created = _now()
            self.clubs[cid] = {
                "id": cid,
                "catalogId": catalog_id,
                "title": sample["title"],
                "category": sample["category"],
                "day": sample["day"],
                "meetTime": sample["meetTime"],
                "room": sample["room"],
                "teacher": sample["teacher"],
                "capacity": sample["capacity"],
                "status": sample["status"],
                "note": sample["note"],
                "createdAt": created.isoformat(),
                "updatedAt": created.isoformat(),
            }

    def register_coordinator(self, name: str, phone: str) -> dict[str, Any]:
        coordinator_id = str(uuid.uuid4())
        coordinator = {
            "id": coordinator_id,
            "name": name.strip(),
            "phone": phone.strip(),
            "createdAt": _now().isoformat(),
        }
        self.coordinators[coordinator_id] = coordinator
        token = secrets.token_urlsafe(24)
        self.tokens[token] = coordinator_id
        return {"token": token, "coordinator": coordinator}

    def coordinator_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        cid = self.tokens.get(token)
        if not cid:
            return None
        return self.coordinators.get(cid)

    def create_catalog(
        self,
        coordinator: dict[str, Any],
        name: str,
        school: str,
        season: str = "",
    ) -> dict[str, Any]:
        clean_season = (season or "").strip()
        if len(clean_season) > 40:
            raise ValueError("Mavsum 40 belgidan oshmasin")

        catalog_id = str(uuid.uuid4())
        for _ in range(20):
            code = _code(6)
            if not any(c["code"] == code for c in self.catalogs.values()):
                break
        else:
            code = uuid.uuid4().hex[:6].upper()

        row = {
            "id": catalog_id,
            "name": name.strip(),
            "school": school.strip(),
            "code": code,
            "season": clean_season,
            "status": "ochiq",
            "coordinatorId": coordinator["id"],
            "createdAt": _now().isoformat(),
        }
        self.catalogs[catalog_id] = row
        return self._enrich_catalog(row)

    def catalogs_for_coordinator(self, coordinator_id: str) -> list[dict[str, Any]]:
        return sorted(
            [c for c in self.catalogs.values() if c["coordinatorId"] == coordinator_id],
            key=lambda c: c["createdAt"],
            reverse=True,
        )

    def catalog_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.catalogs.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_clubs(self, catalog_id: str) -> list[dict[str, Any]]:
        day_order = {d: i for i, d in enumerate(DAYS)}
        rows = [c for c in self.clubs.values() if c["catalogId"] == catalog_id]
        rows.sort(
            key=lambda c: (
                day_order.get(c["day"], 99),
                c["meetTime"],
                c["title"].lower(),
            )
        )
        return rows

    def _enrich_catalog(self, catalog: dict[str, Any]) -> dict[str, Any]:
        return {
            **catalog,
            "statusLabel": STATUS_LABELS.get(catalog["status"], catalog["status"]),
        }

    def _enrich_club(self, club: dict[str, Any]) -> dict[str, Any]:
        return {
            **club,
            "categoryLabel": CATEGORY_LABELS.get(club["category"], club["category"]),
            "dayLabel": DAY_LABELS.get(club["day"], club["day"]),
            "statusLabel": STATUS_LABELS.get(club["status"], club["status"]),
            "isOpen": club["status"] == "ochiq",
        }

    def add_club(
        self,
        coordinator: dict[str, Any],
        catalog_id: str,
        title: str,
        category: str,
        day: str,
        meet_time: str,
        room: str = "",
        teacher: str = "",
        capacity: int = 15,
        status: str = "ochiq",
        note: str = "",
    ) -> dict[str, Any]:
        catalog = self.catalogs.get(catalog_id)
        if not catalog or catalog["coordinatorId"] != coordinator["id"]:
            raise ValueError("Katalog topilmadi yoki ruxsat yo‘q")

        clean_title = title.strip()
        clean_category = category.strip().lower()
        clean_day = day.strip().lower()
        clean_status = status.strip().lower()
        clean_room = (room or "").strip()
        clean_teacher = (teacher or "").strip()
        clean_note = (note or "").strip()

        if len(clean_title) < 2:
            raise ValueError("To‘garak nomi juda qisqa")
        if len(clean_title) > 100:
            raise ValueError("To‘garak nomi 100 belgidan oshmasin")
        if clean_category not in CATEGORIES:
            raise ValueError("Tur: sport / fan / sanat / til / texnika")
        if clean_day not in DAYS:
            raise ValueError("Kun: dushanba–shanba")
        if clean_status not in STATUSES:
            raise ValueError("Holat: ochiq / yopiq")
        if len(clean_room) > 80:
            raise ValueError("Xona 80 belgidan oshmasin")
        if len(clean_teacher) > 80:
            raise ValueError("O‘qituvchi 80 belgidan oshmasin")
        if len(clean_note) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")
        if capacity < 1 or capacity > 200:
            raise ValueError("Joylar soni 1–200 oralig‘ida bo‘lsin")

        clean_time = _norm_time(meet_time)

        for existing in self.clubs.values():
            if (
                existing["catalogId"] == catalog_id
                and existing["title"].lower() == clean_title.lower()
                and existing["day"] == clean_day
                and existing["meetTime"] == clean_time
            ):
                raise ValueError("Shu to‘garak, kun va vaqt allaqachon bor")

        cid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": cid,
            "catalogId": catalog_id,
            "title": clean_title,
            "category": clean_category,
            "day": clean_day,
            "meetTime": clean_time,
            "room": clean_room,
            "teacher": clean_teacher,
            "capacity": int(capacity),
            "status": clean_status,
            "note": clean_note,
            "createdAt": now,
            "updatedAt": now,
        }
        self.clubs[cid] = row
        return self._enrich_club(row)

    def set_club_status(
        self,
        coordinator: dict[str, Any],
        club_id: str,
        status: str,
    ) -> dict[str, Any]:
        club = self.clubs.get(club_id)
        if not club:
            raise ValueError("To‘garak topilmadi")
        catalog = self.catalogs.get(club["catalogId"])
        if not catalog or catalog["coordinatorId"] != coordinator["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError("Holat: ochiq / yopiq")
        club["status"] = clean_status
        club["updatedAt"] = _now().isoformat()
        return self._enrich_club(club)

    def delete_club(self, coordinator: dict[str, Any], club_id: str) -> None:
        club = self.clubs.get(club_id)
        if not club:
            raise ValueError("To‘garak topilmadi")
        catalog = self.catalogs.get(club["catalogId"])
        if not catalog or catalog["coordinatorId"] != coordinator["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.clubs[club_id]

    def _category_counts(self, clubs: list[dict[str, Any]]) -> dict[str, int]:
        counts = {c: 0 for c in CATEGORIES}
        for club in clubs:
            counts[club["category"]] = counts.get(club["category"], 0) + 1
        return counts

    def _status_counts(self, clubs: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for club in clubs:
            counts[club["status"]] = counts.get(club["status"], 0) + 1
        return counts

    def _day_counts(self, clubs: list[dict[str, Any]]) -> dict[str, int]:
        counts = {d: 0 for d in DAYS}
        for club in clubs:
            counts[club["day"]] = counts.get(club["day"], 0) + 1
        return counts

    def public_catalog_view(self, code: str) -> dict[str, Any] | None:
        catalog = self.catalog_by_code(code)
        if not catalog:
            return None
        coordinator = self.coordinators.get(catalog.get("coordinatorId", ""), {})
        clubs = [self._enrich_club(c) for c in self._sorted_clubs(catalog["id"])]
        open_count = sum(1 for c in clubs if c["isOpen"])
        enriched = self._enrich_catalog(catalog)
        return {
            "catalog": {
                "id": enriched["id"],
                "name": enriched["name"],
                "school": enriched["school"],
                "code": enriched["code"],
                "season": enriched["season"],
                "status": enriched["status"],
                "statusLabel": enriched["statusLabel"],
                "coordinatorName": coordinator.get("name", ""),
            },
            "clubs": clubs,
            "clubsCount": len(clubs),
            "openCount": open_count,
            "closedCount": len(clubs) - open_count,
            "categories": CATEGORIES,
            "categoryLabels": CATEGORY_LABELS,
            "categoryCounts": self._category_counts(clubs),
            "statusCounts": self._status_counts(clubs),
            "dayCounts": self._day_counts(clubs),
        }

    def coordinator_desk(self, coordinator: dict[str, Any]) -> dict[str, Any]:
        catalogs = self.catalogs_for_coordinator(coordinator["id"])
        payload = []
        for catalog in catalogs:
            clubs = [self._enrich_club(c) for c in self._sorted_clubs(catalog["id"])]
            open_count = sum(1 for c in clubs if c["isOpen"])
            enriched = self._enrich_catalog(catalog)
            payload.append(
                {
                    **enriched,
                    "clubs": clubs,
                    "clubsCount": len(clubs),
                    "openCount": open_count,
                    "closedCount": len(clubs) - open_count,
                    "categoryCounts": self._category_counts(clubs),
                    "statusCounts": self._status_counts(clubs),
                    "dayCounts": self._day_counts(clubs),
                }
            )
        return {
            "coordinator": coordinator,
            "catalogs": payload,
            "categories": CATEGORIES,
            "categoryLabels": CATEGORY_LABELS,
            "days": DAYS,
            "dayLabels": DAY_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
