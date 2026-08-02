"""In-memory store for AVTOBUS — maktab avtobus marshrutlari."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


SHIFT_TYPES = ["ertalab", "kechki", "maxsus"]

SHIFT_LABELS = {
    "ertalab": "Ertalab",
    "kechki": "Kechki",
    "maxsus": "Maxsus",
}

DIRECTIONS = ["borish", "qaytish"]

DIRECTION_LABELS = {
    "borish": "Borish (uy → maktab)",
    "qaytish": "Qaytish (maktab → uy)",
}

STATUSES = ["faol", "toxtatilgan"]

STATUS_LABELS = {
    "faol": "Faol",
    "toxtatilgan": "To‘xtatilgan",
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
        self.dispatchers: dict[str, dict[str, Any]] = {}
        self.routes: dict[str, dict[str, Any]] = {}
        self.stops: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> dispatcher_id
        self._seed()

    def _seed(self) -> None:
        dispatcher_id = str(uuid.uuid4())
        self.dispatchers[dispatcher_id] = {
            "id": dispatcher_id,
            "name": "Jasur Karimov",
            "phone": "+998901112233",
            "createdAt": _now().isoformat(),
        }
        route_id = str(uuid.uuid4())
        self.routes[route_id] = {
            "id": route_id,
            "name": "1-son marshrut",
            "school": "1-son maktab",
            "code": "7AAVTO",
            "busNumber": "01",
            "shift": "ertalab",
            "status": "faol",
            "dispatcherId": dispatcher_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "title": "Chilonzor-9 bekat",
                "arriveTime": "07:15",
                "direction": "borish",
                "status": "faol",
                "order": 1,
                "note": "Asosiy to‘xtash",
            },
            {
                "title": "Farhod bozori",
                "arriveTime": "07:25",
                "direction": "borish",
                "status": "faol",
                "order": 2,
                "note": "Chap tomonda",
            },
            {
                "title": "Maktab darvozasi",
                "arriveTime": "07:40",
                "direction": "borish",
                "status": "faol",
                "order": 3,
                "note": "Yakuniy bekat",
            },
            {
                "title": "Maktab darvozasi",
                "arriveTime": "15:10",
                "direction": "qaytish",
                "status": "faol",
                "order": 1,
                "note": "Darsdan keyin",
            },
            {
                "title": "Farhod bozori",
                "arriveTime": "15:25",
                "direction": "qaytish",
                "status": "faol",
                "order": 2,
                "note": "",
            },
            {
                "title": "Chilonzor-9 bekat",
                "arriveTime": "15:35",
                "direction": "qaytish",
                "status": "toxtatilgan",
                "order": 3,
                "note": "Vaqtincha yopiq",
            },
        ]
        for sample in samples:
            sid = str(uuid.uuid4())
            created = _now()
            self.stops[sid] = {
                "id": sid,
                "routeId": route_id,
                "title": sample["title"],
                "arriveTime": sample["arriveTime"],
                "direction": sample["direction"],
                "status": sample["status"],
                "order": sample["order"],
                "note": sample["note"],
                "createdAt": created.isoformat(),
                "updatedAt": created.isoformat(),
            }

    def register_dispatcher(self, name: str, phone: str) -> dict[str, Any]:
        dispatcher_id = str(uuid.uuid4())
        dispatcher = {
            "id": dispatcher_id,
            "name": name.strip(),
            "phone": phone.strip(),
            "createdAt": _now().isoformat(),
        }
        self.dispatchers[dispatcher_id] = dispatcher
        token = secrets.token_urlsafe(24)
        self.tokens[token] = dispatcher_id
        return {"token": token, "dispatcher": dispatcher}

    def dispatcher_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        did = self.tokens.get(token)
        if not did:
            return None
        return self.dispatchers.get(did)

    def create_route(
        self,
        dispatcher: dict[str, Any],
        name: str,
        school: str,
        bus_number: str = "",
        shift: str = "ertalab",
    ) -> dict[str, Any]:
        clean_shift = shift.strip().lower()
        if clean_shift not in SHIFT_TYPES:
            raise ValueError("Smena: ertalab / kechki / maxsus")
        clean_bus = (bus_number or "").strip()
        if len(clean_bus) > 20:
            raise ValueError("Avtobus raqami 20 belgidan oshmasin")

        route_id = str(uuid.uuid4())
        for _ in range(20):
            code = _code(6)
            if not any(r["code"] == code for r in self.routes.values()):
                break
        else:
            code = uuid.uuid4().hex[:6].upper()

        row = {
            "id": route_id,
            "name": name.strip(),
            "school": school.strip(),
            "code": code,
            "busNumber": clean_bus,
            "shift": clean_shift,
            "status": "faol",
            "dispatcherId": dispatcher["id"],
            "createdAt": _now().isoformat(),
        }
        self.routes[route_id] = row
        return self._enrich_route(row)

    def routes_for_dispatcher(self, dispatcher_id: str) -> list[dict[str, Any]]:
        return sorted(
            [r for r in self.routes.values() if r["dispatcherId"] == dispatcher_id],
            key=lambda r: r["createdAt"],
            reverse=True,
        )

    def route_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.routes.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_stops(self, route_id: str) -> list[dict[str, Any]]:
        rows = [s for s in self.stops.values() if s["routeId"] == route_id]
        rows.sort(
            key=lambda s: (
                0 if s["direction"] == "borish" else 1,
                s.get("order", 0),
                s["arriveTime"],
                s["title"].lower(),
            )
        )
        return rows

    def _enrich_route(self, route: dict[str, Any]) -> dict[str, Any]:
        return {
            **route,
            "shiftLabel": SHIFT_LABELS.get(route["shift"], route["shift"]),
            "statusLabel": STATUS_LABELS.get(route["status"], route["status"]),
        }

    def _enrich_stop(self, stop: dict[str, Any]) -> dict[str, Any]:
        return {
            **stop,
            "directionLabel": DIRECTION_LABELS.get(stop["direction"], stop["direction"]),
            "statusLabel": STATUS_LABELS.get(stop["status"], stop["status"]),
            "isActive": stop["status"] == "faol",
        }

    def add_stop(
        self,
        dispatcher: dict[str, Any],
        route_id: str,
        title: str,
        arrive_time: str,
        direction: str,
        status: str = "faol",
        order: int = 1,
        note: str = "",
    ) -> dict[str, Any]:
        route = self.routes.get(route_id)
        if not route or route["dispatcherId"] != dispatcher["id"]:
            raise ValueError("Marshrut topilmadi yoki ruxsat yo‘q")

        clean_title = title.strip()
        clean_direction = direction.strip().lower()
        clean_status = status.strip().lower()
        clean_note = (note or "").strip()

        if len(clean_title) < 2:
            raise ValueError("Bekat nomi juda qisqa")
        if len(clean_title) > 100:
            raise ValueError("Bekat nomi 100 belgidan oshmasin")
        if clean_direction not in DIRECTIONS:
            raise ValueError("Yo‘nalish: borish / qaytish")
        if clean_status not in STATUSES:
            raise ValueError("Holat: faol / toxtatilgan")
        if len(clean_note) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")
        if order < 1 or order > 99:
            raise ValueError("Tartib 1–99 oralig‘ida bo‘lsin")

        clean_time = _norm_time(arrive_time)

        for existing in self.stops.values():
            if (
                existing["routeId"] == route_id
                and existing["title"].lower() == clean_title.lower()
                and existing["arriveTime"] == clean_time
                and existing["direction"] == clean_direction
            ):
                raise ValueError("Shu bekat, vaqt va yo‘nalish allaqachon bor")

        sid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": sid,
            "routeId": route_id,
            "title": clean_title,
            "arriveTime": clean_time,
            "direction": clean_direction,
            "status": clean_status,
            "order": int(order),
            "note": clean_note,
            "createdAt": now,
            "updatedAt": now,
        }
        self.stops[sid] = row
        return self._enrich_stop(row)

    def set_stop_status(
        self,
        dispatcher: dict[str, Any],
        stop_id: str,
        status: str,
    ) -> dict[str, Any]:
        stop = self.stops.get(stop_id)
        if not stop:
            raise ValueError("Bekat topilmadi")
        route = self.routes.get(stop["routeId"])
        if not route or route["dispatcherId"] != dispatcher["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError("Holat: faol / toxtatilgan")
        stop["status"] = clean_status
        stop["updatedAt"] = _now().isoformat()
        return self._enrich_stop(stop)

    def delete_stop(self, dispatcher: dict[str, Any], stop_id: str) -> None:
        stop = self.stops.get(stop_id)
        if not stop:
            raise ValueError("Bekat topilmadi")
        route = self.routes.get(stop["routeId"])
        if not route or route["dispatcherId"] != dispatcher["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.stops[stop_id]

    def _direction_counts(self, stops: list[dict[str, Any]]) -> dict[str, int]:
        counts = {d: 0 for d in DIRECTIONS}
        for stop in stops:
            counts[stop["direction"]] = counts.get(stop["direction"], 0) + 1
        return counts

    def _status_counts(self, stops: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for stop in stops:
            counts[stop["status"]] = counts.get(stop["status"], 0) + 1
        return counts

    def public_route_view(self, code: str) -> dict[str, Any] | None:
        route = self.route_by_code(code)
        if not route:
            return None
        dispatcher = self.dispatchers.get(route.get("dispatcherId", ""), {})
        stops = [self._enrich_stop(s) for s in self._sorted_stops(route["id"])]
        active = sum(1 for s in stops if s["isActive"])
        enriched = self._enrich_route(route)
        return {
            "route": {
                "id": enriched["id"],
                "name": enriched["name"],
                "school": enriched["school"],
                "code": enriched["code"],
                "busNumber": enriched["busNumber"],
                "shift": enriched["shift"],
                "shiftLabel": enriched["shiftLabel"],
                "status": enriched["status"],
                "statusLabel": enriched["statusLabel"],
                "dispatcherName": dispatcher.get("name", ""),
            },
            "stops": stops,
            "stopsCount": len(stops),
            "activeCount": active,
            "pausedCount": len(stops) - active,
            "directions": DIRECTIONS,
            "directionLabels": DIRECTION_LABELS,
            "directionCounts": self._direction_counts(stops),
            "statusCounts": self._status_counts(stops),
        }

    def dispatcher_desk(self, dispatcher: dict[str, Any]) -> dict[str, Any]:
        routes = self.routes_for_dispatcher(dispatcher["id"])
        payload = []
        for route in routes:
            stops = [self._enrich_stop(s) for s in self._sorted_stops(route["id"])]
            active = sum(1 for s in stops if s["isActive"])
            enriched = self._enrich_route(route)
            payload.append(
                {
                    **enriched,
                    "stops": stops,
                    "stopsCount": len(stops),
                    "activeCount": active,
                    "pausedCount": len(stops) - active,
                    "directionCounts": self._direction_counts(stops),
                    "statusCounts": self._status_counts(stops),
                }
            )
        return {
            "dispatcher": dispatcher,
            "routes": payload,
            "shifts": SHIFT_TYPES,
            "shiftLabels": SHIFT_LABELS,
            "directions": DIRECTIONS,
            "directionLabels": DIRECTION_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
