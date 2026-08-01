"""In-memory store for OVQAT — maktab oshxona menyusi."""

from __future__ import annotations

import secrets
import uuid
from datetime import date, datetime, timedelta, timezone
from typing import Any


MEAL_TYPES = ["nonushta", "tushlik", "poldnik"]

MEAL_LABELS = {
    "nonushta": "Nonushta",
    "tushlik": "Tushlik",
    "poldnik": "Poldnik",
}

MEAL_ORDER = {name: idx for idx, name in enumerate(MEAL_TYPES)}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _today() -> date:
    return datetime.now().date()


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _parse_day(value: str) -> str:
    try:
        return date.fromisoformat(value.strip()).isoformat()
    except ValueError as exc:
        raise ValueError("Sana YYYY-MM-DD formatida bo‘lsin") from exc


class Store:
    def __init__(self) -> None:
        self.managers: dict[str, dict[str, Any]] = {}
        self.canteens: dict[str, dict[str, Any]] = {}
        self.menus: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> manager_id
        self._seed()

    def _seed(self) -> None:
        manager_id = str(uuid.uuid4())
        self.managers[manager_id] = {
            "id": manager_id,
            "name": "Dilnoza Karimova",
            "phone": "+998901112233",
            "createdAt": _now().isoformat(),
        }
        canteen_id = str(uuid.uuid4())
        self.canteens[canteen_id] = {
            "id": canteen_id,
            "name": "1-son maktab oshxonasi",
            "school": "1-son maktab",
            "code": "7AOVQT",
            "managerId": manager_id,
            "createdAt": _now().isoformat(),
        }

        today = _today()
        samples = [
            {
                "day": today.isoformat(),
                "mealType": "nonushta",
                "title": "Issiq nonushta",
                "dishes": "Guruch bo‘tqasi, non, choy, olma",
                "note": "07:45–08:15",
                "vegetarian": False,
            },
            {
                "day": today.isoformat(),
                "mealType": "tushlik",
                "title": "Asosiy tushlik",
                "dishes": "Mastava, tovuq kotleti, salat, kompot",
                "note": "Bugungi asosiy menyu",
                "vegetarian": False,
            },
            {
                "day": today.isoformat(),
                "mealType": "poldnik",
                "title": "Yengil poldnik",
                "dishes": "Yogurt, pechenye, banan",
                "note": "15:30 dan keyin",
                "vegetarian": True,
            },
            {
                "day": (today + timedelta(days=1)).isoformat(),
                "mealType": "tushlik",
                "title": "Ertangi tushlik",
                "dishes": "Sho‘rva, manti, sabzavot, choy",
                "note": "",
                "vegetarian": False,
            },
            {
                "day": (today + timedelta(days=2)).isoformat(),
                "mealType": "tushlik",
                "title": "Vegetarian kun",
                "dishes": "Loviya sho‘rva, sabzavotli plov, salat, meva",
                "note": "Go‘shtsiz menyu",
                "vegetarian": True,
            },
        ]
        for sample in samples:
            mid = str(uuid.uuid4())
            created = _now()
            self.menus[mid] = {
                "id": mid,
                "canteenId": canteen_id,
                "day": sample["day"],
                "mealType": sample["mealType"],
                "title": sample["title"],
                "dishes": sample["dishes"],
                "note": sample["note"],
                "vegetarian": sample["vegetarian"],
                "createdAt": created.isoformat(),
                "updatedAt": created.isoformat(),
            }

    def register_manager(self, name: str, phone: str) -> dict[str, Any]:
        manager_id = str(uuid.uuid4())
        manager = {
            "id": manager_id,
            "name": name.strip(),
            "phone": phone.strip(),
            "createdAt": _now().isoformat(),
        }
        self.managers[manager_id] = manager
        token = secrets.token_urlsafe(24)
        self.tokens[token] = manager_id
        return {"token": token, "manager": manager}

    def manager_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        mid = self.tokens.get(token)
        if not mid:
            return None
        return self.managers.get(mid)

    def create_canteen(self, manager: dict[str, Any], name: str, school: str) -> dict[str, Any]:
        canteen_id = str(uuid.uuid4())
        for _ in range(20):
            code = _code(6)
            if not any(c["code"] == code for c in self.canteens.values()):
                break
        else:
            code = uuid.uuid4().hex[:6].upper()
        row = {
            "id": canteen_id,
            "name": name.strip(),
            "school": school.strip(),
            "code": code,
            "managerId": manager["id"],
            "createdAt": _now().isoformat(),
        }
        self.canteens[canteen_id] = row
        return row

    def canteens_for_manager(self, manager_id: str) -> list[dict[str, Any]]:
        return sorted(
            [c for c in self.canteens.values() if c["managerId"] == manager_id],
            key=lambda c: c["createdAt"],
            reverse=True,
        )

    def canteen_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.canteens.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_menus(self, canteen_id: str) -> list[dict[str, Any]]:
        rows = [m for m in self.menus.values() if m["canteenId"] == canteen_id]
        rows.sort(
            key=lambda m: (
                m["day"],
                MEAL_ORDER.get(m["mealType"], 99),
                m["createdAt"],
            )
        )
        return rows

    def _enrich_menu(self, menu: dict[str, Any]) -> dict[str, Any]:
        today = _today().isoformat()
        return {
            **menu,
            "mealLabel": MEAL_LABELS.get(menu["mealType"], menu["mealType"]),
            "isToday": menu["day"] == today,
        }

    def add_menu(
        self,
        manager: dict[str, Any],
        canteen_id: str,
        day: str,
        meal_type: str,
        title: str,
        dishes: str,
        note: str = "",
        vegetarian: bool = False,
    ) -> dict[str, Any]:
        canteen = self.canteens.get(canteen_id)
        if not canteen or canteen["managerId"] != manager["id"]:
            raise ValueError("Oshxona topilmadi yoki ruxsat yo‘q")

        clean_day = _parse_day(day)
        clean_title = title.strip()
        clean_dishes = dishes.strip()
        clean_note = (note or "").strip()
        meal = meal_type.strip().lower()

        if len(clean_title) < 2:
            raise ValueError("Sarlavha juda qisqa")
        if len(clean_dishes) < 2:
            raise ValueError("Taomlar ro‘yxati juda qisqa")
        if meal not in MEAL_TYPES:
            raise ValueError("Tur: nonushta / tushlik / poldnik")
        if len(clean_title) > 120:
            raise ValueError("Sarlavha 120 belgidan oshmasin")
        if len(clean_dishes) > 1000:
            raise ValueError("Taomlar 1000 belgidan oshmasin")
        if len(clean_note) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")

        for existing in self.menus.values():
            if (
                existing["canteenId"] == canteen_id
                and existing["day"] == clean_day
                and existing["mealType"] == meal
            ):
                raise ValueError("Shu kun va ovqat turi allaqachon mavjud")

        mid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": mid,
            "canteenId": canteen_id,
            "day": clean_day,
            "mealType": meal,
            "title": clean_title,
            "dishes": clean_dishes,
            "note": clean_note,
            "vegetarian": bool(vegetarian),
            "createdAt": now,
            "updatedAt": now,
        }
        self.menus[mid] = row
        return self._enrich_menu(row)

    def delete_menu(self, manager: dict[str, Any], menu_id: str) -> None:
        menu = self.menus.get(menu_id)
        if not menu:
            raise ValueError("Menyu topilmadi")
        canteen = self.canteens.get(menu["canteenId"])
        if not canteen or canteen["managerId"] != manager["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.menus[menu_id]

    def _meal_counts(self, menus: list[dict[str, Any]]) -> dict[str, int]:
        counts = {m: 0 for m in MEAL_TYPES}
        for menu in menus:
            counts[menu["mealType"]] = counts.get(menu["mealType"], 0) + 1
        return counts

    def _group_by_day(self, menus: list[dict[str, Any]]) -> list[dict[str, Any]]:
        groups: dict[str, list[dict[str, Any]]] = {}
        for menu in menus:
            groups.setdefault(menu["day"], []).append(menu)
        today = _today().isoformat()
        result = []
        for day in sorted(groups.keys()):
            result.append(
                {
                    "day": day,
                    "isToday": day == today,
                    "menus": groups[day],
                }
            )
        # Today first, then upcoming, then past
        result.sort(key=lambda g: (0 if g["isToday"] else 1, g["day"]))
        return result

    def public_canteen_view(self, code: str) -> dict[str, Any] | None:
        canteen = self.canteen_by_code(code)
        if not canteen:
            return None
        manager = self.managers.get(canteen.get("managerId", ""), {})
        menus = [self._enrich_menu(m) for m in self._sorted_menus(canteen["id"])]
        today_count = sum(1 for m in menus if m["isToday"])
        return {
            "canteen": {
                "id": canteen["id"],
                "name": canteen["name"],
                "school": canteen["school"],
                "code": canteen["code"],
                "managerName": manager.get("name", ""),
            },
            "menus": menus,
            "days": self._group_by_day(menus),
            "menusCount": len(menus),
            "todayCount": today_count,
            "mealTypes": MEAL_TYPES,
            "mealLabels": MEAL_LABELS,
            "mealCounts": self._meal_counts(menus),
            "today": _today().isoformat(),
        }

    def manager_desk(self, manager: dict[str, Any]) -> dict[str, Any]:
        canteens = self.canteens_for_manager(manager["id"])
        payload = []
        for canteen in canteens:
            menus = [self._enrich_menu(m) for m in self._sorted_menus(canteen["id"])]
            payload.append(
                {
                    **canteen,
                    "menus": menus,
                    "days": self._group_by_day(menus),
                    "menusCount": len(menus),
                    "todayCount": sum(1 for m in menus if m["isToday"]),
                    "mealCounts": self._meal_counts(menus),
                }
            )
        return {
            "manager": manager,
            "canteens": payload,
            "mealTypes": MEAL_TYPES,
            "mealLabels": MEAL_LABELS,
            "today": _today().isoformat(),
        }


store = Store()
