"""In-memory store for TADBIR — maktab tadbirlari."""

from __future__ import annotations

import secrets
import uuid
from datetime import date, datetime, timedelta, timezone
from typing import Any


EVENT_TYPES = ["bayram", "yigilis", "sport", "konsert", "ekskursiya"]

TYPE_LABELS = {
    "bayram": "Bayram",
    "yigilis": "Yig‘ilish",
    "sport": "Sport",
    "konsert": "Konsert",
    "ekskursiya": "Ekskursiya",
}

STATUSES = ["rejalashtirilgan", "yakunlangan"]

STATUS_LABELS = {
    "rejalashtirilgan": "Rejalashtirilgan",
    "yakunlangan": "Yakunlangan",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _today() -> date:
    return datetime.now().date()


class Store:
    def __init__(self) -> None:
        self.organizers: dict[str, dict[str, Any]] = {}
        self.calendars: dict[str, dict[str, Any]] = {}
        self.events: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> organizer_id
        self._seed()

    def _seed(self) -> None:
        organizer_id = str(uuid.uuid4())
        self.organizers[organizer_id] = {
            "id": organizer_id,
            "name": "Madina Yusupova",
            "phone": "+998901112233",
            "createdAt": _now().isoformat(),
        }
        calendar_id = str(uuid.uuid4())
        self.calendars[calendar_id] = {
            "id": calendar_id,
            "name": "1-son maktab tadbirlari",
            "school": "1-son maktab",
            "code": "7ATDBR",
            "organizerId": organizer_id,
            "createdAt": _now().isoformat(),
        }

        today = _today()
        samples = [
            {
                "title": "Mustaqillik kuni bayrami",
                "eventDate": (today + timedelta(days=3)).isoformat(),
                "eventType": "bayram",
                "status": "rejalashtirilgan",
                "place": "Maktab hovlisi",
                "audience": "Barcha sinflar",
                "note": "Soat 10:00, ota-onalar taklif etiladi",
            },
            {
                "title": "Ota-ona yig‘ilishi",
                "eventDate": (today + timedelta(days=5)).isoformat(),
                "eventType": "yigilis",
                "status": "rejalashtirilgan",
                "place": "Akt zal",
                "audience": "9–11 sinflar",
                "note": "Chorak yakunlari haqida",
            },
            {
                "title": "Futbol turniri",
                "eventDate": (today + timedelta(days=8)).isoformat(),
                "eventType": "sport",
                "status": "rejalashtirilgan",
                "place": "Sport maydoni",
                "audience": "7–9 sinflar",
                "note": "Jamoalar ertalab yoziladi",
            },
            {
                "title": "Bahorgi konsert",
                "eventDate": (today - timedelta(days=4)).isoformat(),
                "eventType": "konsert",
                "status": "yakunlangan",
                "place": "Akt zal",
                "audience": "Barcha sinflar",
                "note": "Qo‘shiq va raqs dasturi o‘tdi",
            },
            {
                "title": "Muzeyga ekskursiya",
                "eventDate": (today + timedelta(days=12)).isoformat(),
                "eventType": "ekskursiya",
                "status": "rejalashtirilgan",
                "place": "Tarix muzeyi",
                "audience": "6-A, 6-B",
                "note": "Avtobus 09:00 da maktab oldida",
            },
        ]
        for sample in samples:
            eid = str(uuid.uuid4())
            created = _now()
            self.events[eid] = {
                "id": eid,
                "calendarId": calendar_id,
                "title": sample["title"],
                "eventDate": sample["eventDate"],
                "eventType": sample["eventType"],
                "status": sample["status"],
                "place": sample["place"],
                "audience": sample["audience"],
                "note": sample["note"],
                "createdAt": created.isoformat(),
                "updatedAt": created.isoformat(),
            }

    def register_organizer(self, name: str, phone: str) -> dict[str, Any]:
        organizer_id = str(uuid.uuid4())
        organizer = {
            "id": organizer_id,
            "name": name.strip(),
            "phone": phone.strip(),
            "createdAt": _now().isoformat(),
        }
        self.organizers[organizer_id] = organizer
        token = secrets.token_urlsafe(24)
        self.tokens[token] = organizer_id
        return {"token": token, "organizer": organizer}

    def organizer_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        oid = self.tokens.get(token)
        if not oid:
            return None
        return self.organizers.get(oid)

    def create_calendar(self, organizer: dict[str, Any], name: str, school: str) -> dict[str, Any]:
        calendar_id = str(uuid.uuid4())
        for _ in range(20):
            code = _code(6)
            if not any(c["code"] == code for c in self.calendars.values()):
                break
        else:
            code = uuid.uuid4().hex[:6].upper()
        row = {
            "id": calendar_id,
            "name": name.strip(),
            "school": school.strip(),
            "code": code,
            "organizerId": organizer["id"],
            "createdAt": _now().isoformat(),
        }
        self.calendars[calendar_id] = row
        return row

    def calendars_for_organizer(self, organizer_id: str) -> list[dict[str, Any]]:
        return sorted(
            [c for c in self.calendars.values() if c["organizerId"] == organizer_id],
            key=lambda c: c["createdAt"],
            reverse=True,
        )

    def calendar_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.calendars.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_events(self, calendar_id: str) -> list[dict[str, Any]]:
        rows = [e for e in self.events.values() if e["calendarId"] == calendar_id]
        rows.sort(
            key=lambda e: (
                0 if e["status"] == "rejalashtirilgan" else 1,
                e["eventDate"],
                e["title"].lower(),
            )
        )
        return rows

    def _enrich_event(self, event: dict[str, Any]) -> dict[str, Any]:
        today = _today().isoformat()
        return {
            **event,
            "typeLabel": TYPE_LABELS.get(event["eventType"], event["eventType"]),
            "statusLabel": STATUS_LABELS.get(event["status"], event["status"]),
            "isUpcoming": event["status"] == "rejalashtirilgan" and event["eventDate"] >= today,
            "isPast": event["eventDate"] < today or event["status"] == "yakunlangan",
        }

    def add_event(
        self,
        organizer: dict[str, Any],
        calendar_id: str,
        title: str,
        event_date: str,
        event_type: str,
        status: str = "rejalashtirilgan",
        place: str = "",
        audience: str = "",
        note: str = "",
    ) -> dict[str, Any]:
        calendar = self.calendars.get(calendar_id)
        if not calendar or calendar["organizerId"] != organizer["id"]:
            raise ValueError("Tadbirlar taqvimi topilmadi yoki ruxsat yo‘q")

        clean_title = title.strip()
        clean_date = event_date.strip()
        clean_type = event_type.strip().lower()
        clean_status = status.strip().lower()
        clean_place = (place or "").strip()
        clean_audience = (audience or "").strip()
        clean_note = (note or "").strip()

        if len(clean_title) < 2:
            raise ValueError("Tadbir nomi juda qisqa")
        if clean_type not in EVENT_TYPES:
            raise ValueError("Tur: bayram / yigilis / sport / konsert / ekskursiya")
        if clean_status not in STATUSES:
            raise ValueError("Holat: rejalashtirilgan / yakunlangan")
        if len(clean_title) > 100:
            raise ValueError("Tadbir nomi 100 belgidan oshmasin")
        if len(clean_place) > 80:
            raise ValueError("Joy 80 belgidan oshmasin")
        if len(clean_audience) > 80:
            raise ValueError("Ishtirokchilar 80 belgidan oshmasin")
        if len(clean_note) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")

        try:
            date.fromisoformat(clean_date)
        except ValueError as exc:
            raise ValueError("Sana YYYY-MM-DD formatida bo‘lsin") from exc

        for existing in self.events.values():
            if (
                existing["calendarId"] == calendar_id
                and existing["title"].lower() == clean_title.lower()
                and existing["eventDate"] == clean_date
            ):
                raise ValueError("Shu nom va sana allaqachon taqvimda bor")

        eid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": eid,
            "calendarId": calendar_id,
            "title": clean_title,
            "eventDate": clean_date,
            "eventType": clean_type,
            "status": clean_status,
            "place": clean_place,
            "audience": clean_audience,
            "note": clean_note,
            "createdAt": now,
            "updatedAt": now,
        }
        self.events[eid] = row
        return self._enrich_event(row)

    def set_event_status(
        self,
        organizer: dict[str, Any],
        event_id: str,
        status: str,
    ) -> dict[str, Any]:
        event = self.events.get(event_id)
        if not event:
            raise ValueError("Tadbir topilmadi")
        calendar = self.calendars.get(event["calendarId"])
        if not calendar or calendar["organizerId"] != organizer["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError("Holat: rejalashtirilgan / yakunlangan")
        event["status"] = clean_status
        event["updatedAt"] = _now().isoformat()
        return self._enrich_event(event)

    def delete_event(self, organizer: dict[str, Any], event_id: str) -> None:
        event = self.events.get(event_id)
        if not event:
            raise ValueError("Tadbir topilmadi")
        calendar = self.calendars.get(event["calendarId"])
        if not calendar or calendar["organizerId"] != organizer["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.events[event_id]

    def _type_counts(self, events: list[dict[str, Any]]) -> dict[str, int]:
        counts = {t: 0 for t in EVENT_TYPES}
        for event in events:
            counts[event["eventType"]] = counts.get(event["eventType"], 0) + 1
        return counts

    def _status_counts(self, events: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for event in events:
            counts[event["status"]] = counts.get(event["status"], 0) + 1
        return counts

    def public_calendar_view(self, code: str) -> dict[str, Any] | None:
        calendar = self.calendar_by_code(code)
        if not calendar:
            return None
        organizer = self.organizers.get(calendar.get("organizerId", ""), {})
        events = [self._enrich_event(e) for e in self._sorted_events(calendar["id"])]
        upcoming = sum(1 for e in events if e["isUpcoming"])
        return {
            "calendar": {
                "id": calendar["id"],
                "name": calendar["name"],
                "school": calendar["school"],
                "code": calendar["code"],
                "organizerName": organizer.get("name", ""),
            },
            "events": events,
            "eventsCount": len(events),
            "upcomingCount": upcoming,
            "doneCount": len(events) - upcoming,
            "types": EVENT_TYPES,
            "typeLabels": TYPE_LABELS,
            "typeCounts": self._type_counts(events),
            "statusCounts": self._status_counts(events),
        }

    def organizer_desk(self, organizer: dict[str, Any]) -> dict[str, Any]:
        calendars = self.calendars_for_organizer(organizer["id"])
        payload = []
        for calendar in calendars:
            events = [self._enrich_event(e) for e in self._sorted_events(calendar["id"])]
            upcoming = sum(1 for e in events if e["isUpcoming"])
            payload.append(
                {
                    **calendar,
                    "events": events,
                    "eventsCount": len(events),
                    "upcomingCount": upcoming,
                    "doneCount": len(events) - upcoming,
                    "typeCounts": self._type_counts(events),
                    "statusCounts": self._status_counts(events),
                }
            )
        return {
            "organizer": organizer,
            "calendars": payload,
            "types": EVENT_TYPES,
            "typeLabels": TYPE_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
