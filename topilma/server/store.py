"""In-memory store for TOPILMA — maktab topilmalar byurosi."""

from __future__ import annotations

import secrets
import uuid
from datetime import date, datetime, timezone
from typing import Any


KINDS = ["kiyim", "sumka", "elektronika", "hujjat", "kalit", "boshqa"]

KIND_LABELS = {
    "kiyim": "Kiyim",
    "sumka": "Sumka",
    "elektronika": "Elektronika",
    "hujjat": "Hujjat",
    "kalit": "Kalit",
    "boshqa": "Boshqa",
}

STATUSES = ["saqlanmoqda", "egasiga_berildi", "yopiq"]

STATUS_LABELS = {
    "saqlanmoqda": "Saqlanmoqda",
    "egasiga_berildi": "Egasiga berildi",
    "yopiq": "Yopiq",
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


class Store:
    def __init__(self) -> None:
        self.staff: dict[str, dict[str, Any]] = {}
        self.desks: dict[str, dict[str, Any]] = {}
        self.items: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> staff_id
        self._seed()

    def _seed(self) -> None:
        staff_id = str(uuid.uuid4())
        self.staff[staff_id] = {
            "id": staff_id,
            "name": "Dilnoza Rahimova",
            "phone": "+998901223344",
            "createdAt": _now().isoformat(),
        }
        desk_id = str(uuid.uuid4())
        self.desks[desk_id] = {
            "id": desk_id,
            "name": "1-son maktab topilmalar",
            "school": "1-son maktab",
            "code": "7ATOPL",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "title": "Qora kurtka",
                "kind": "kiyim",
                "foundDate": "2026-07-28",
                "place": "Sport zal yonida",
                "color": "qora",
                "status": "saqlanmoqda",
                "note": "Ichida ism yozilmagan",
                "contact": "Navbatchi xona",
            },
            {
                "title": "Ko‘k ryukzak",
                "kind": "sumka",
                "foundDate": "2026-07-29",
                "place": "2-qavat koridor",
                "color": "ko‘k",
                "status": "saqlanmoqda",
                "note": "Ichida matematika daftari bor",
                "contact": "",
            },
            {
                "title": "Simsiz quloqchin",
                "kind": "elektronika",
                "foundDate": "2026-07-30",
                "place": "Informatika kabineti",
                "color": "oq",
                "status": "egasiga_berildi",
                "note": "7-A o‘quvchisiga qaytarildi",
                "contact": "",
            },
            {
                "title": "Talaba guvohnomasi",
                "kind": "hujjat",
                "foundDate": "2026-08-01",
                "place": "Oshxona",
                "color": "",
                "status": "saqlanmoqda",
                "note": "Ism: A. Karimov",
                "contact": "Direktor o‘rinbosari",
            },
            {
                "title": "Kalitlar to‘plami",
                "kind": "kalit",
                "foundDate": "2026-08-01",
                "place": "Kirish darvozasi",
                "color": "kumush",
                "status": "yopiq",
                "note": "30 kun saqlangan, arxiv",
                "contact": "",
            },
        ]
        for sample in samples:
            iid = str(uuid.uuid4())
            created = _now()
            self.items[iid] = {
                "id": iid,
                "deskId": desk_id,
                "title": sample["title"],
                "kind": sample["kind"],
                "foundDate": sample["foundDate"],
                "place": sample["place"],
                "color": sample["color"],
                "status": sample["status"],
                "note": sample["note"],
                "contact": sample["contact"],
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

    def create_desk(
        self,
        staff: dict[str, Any],
        name: str,
        school: str,
        term: str = "",
    ) -> dict[str, Any]:
        clean_term = (term or "").strip()
        if len(clean_term) > 40:
            raise ValueError("Chorak / muddat 40 belgidan oshmasin")

        desk_id = str(uuid.uuid4())
        for _ in range(20):
            code = _code(6)
            if not any(d["code"] == code for d in self.desks.values()):
                break
        else:
            code = uuid.uuid4().hex[:6].upper()

        row = {
            "id": desk_id,
            "name": name.strip(),
            "school": school.strip(),
            "code": code,
            "term": clean_term,
            "status": "ochiq",
            "staffId": staff["id"],
            "createdAt": _now().isoformat(),
        }
        self.desks[desk_id] = row
        return self._enrich_desk(row)

    def desks_for_staff(self, staff_id: str) -> list[dict[str, Any]]:
        return sorted(
            [d for d in self.desks.values() if d["staffId"] == staff_id],
            key=lambda d: d["createdAt"],
            reverse=True,
        )

    def desk_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.desks.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_items(self, desk_id: str) -> list[dict[str, Any]]:
        rows = [i for i in self.items.values() if i["deskId"] == desk_id]
        rows.sort(
            key=lambda i: (
                i["foundDate"],
                i["title"].lower(),
            ),
            reverse=True,
        )
        return rows

    def _enrich_desk(self, desk: dict[str, Any]) -> dict[str, Any]:
        return {
            **desk,
            "statusLabel": "Ochiq" if desk["status"] == "ochiq" else desk["status"],
        }

    def _enrich_item(self, item: dict[str, Any]) -> dict[str, Any]:
        return {
            **item,
            "kindLabel": KIND_LABELS.get(item["kind"], item["kind"]),
            "statusLabel": STATUS_LABELS.get(item["status"], item["status"]),
            "isStored": item["status"] == "saqlanmoqda",
        }

    def add_item(
        self,
        staff: dict[str, Any],
        desk_id: str,
        title: str,
        kind: str,
        found_date: str,
        place: str = "",
        color: str = "",
        status: str = "saqlanmoqda",
        note: str = "",
        contact: str = "",
    ) -> dict[str, Any]:
        desk = self.desks.get(desk_id)
        if not desk or desk["staffId"] != staff["id"]:
            raise ValueError("Byuro topilmadi yoki ruxsat yo‘q")

        clean_title = title.strip()
        clean_kind = kind.strip().lower()
        clean_status = status.strip().lower()
        clean_place = (place or "").strip()
        clean_color = (color or "").strip()
        clean_note = (note or "").strip()
        clean_contact = (contact or "").strip()

        if len(clean_title) < 2:
            raise ValueError("Buyum nomi juda qisqa")
        if len(clean_title) > 100:
            raise ValueError("Buyum nomi 100 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: kiyim / sumka / elektronika / hujjat / kalit / boshqa"
            )
        if clean_status not in STATUSES:
            raise ValueError("Holat: saqlanmoqda / egasiga_berildi / yopiq")
        if len(clean_place) > 80:
            raise ValueError("Joy 80 belgidan oshmasin")
        if len(clean_color) > 40:
            raise ValueError("Rang 40 belgidan oshmasin")
        if len(clean_note) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")
        if len(clean_contact) > 80:
            raise ValueError("Aloqa 80 belgidan oshmasin")

        clean_date = _norm_date(found_date)

        for existing in self.items.values():
            if (
                existing["deskId"] == desk_id
                and existing["foundDate"] == clean_date
                and existing["place"].lower() == clean_place.lower()
                and existing["title"].lower() == clean_title.lower()
            ):
                raise ValueError("Shu buyum, sana va joy allaqachon bor")

        iid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": iid,
            "deskId": desk_id,
            "title": clean_title,
            "kind": clean_kind,
            "foundDate": clean_date,
            "place": clean_place,
            "color": clean_color,
            "status": clean_status,
            "note": clean_note,
            "contact": clean_contact,
            "createdAt": now,
            "updatedAt": now,
        }
        self.items[iid] = row
        return self._enrich_item(row)

    def set_item_status(
        self,
        staff: dict[str, Any],
        item_id: str,
        status: str,
    ) -> dict[str, Any]:
        item = self.items.get(item_id)
        if not item:
            raise ValueError("Buyum topilmadi")
        desk = self.desks.get(item["deskId"])
        if not desk or desk["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError("Holat: saqlanmoqda / egasiga_berildi / yopiq")
        item["status"] = clean_status
        item["updatedAt"] = _now().isoformat()
        return self._enrich_item(item)

    def delete_item(self, staff: dict[str, Any], item_id: str) -> None:
        item = self.items.get(item_id)
        if not item:
            raise ValueError("Buyum topilmadi")
        desk = self.desks.get(item["deskId"])
        if not desk or desk["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.items[item_id]

    def _kind_counts(self, items: list[dict[str, Any]]) -> dict[str, int]:
        counts = {k: 0 for k in KINDS}
        for item in items:
            counts[item["kind"]] = counts.get(item["kind"], 0) + 1
        return counts

    def _status_counts(self, items: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for item in items:
            counts[item["status"]] = counts.get(item["status"], 0) + 1
        return counts

    def public_desk_view(self, code: str) -> dict[str, Any] | None:
        desk = self.desk_by_code(code)
        if not desk:
            return None
        person = self.staff.get(desk.get("staffId", ""), {})
        items = [self._enrich_item(i) for i in self._sorted_items(desk["id"])]
        stored_count = sum(1 for i in items if i["isStored"])
        enriched = self._enrich_desk(desk)
        return {
            "desk": {
                "id": enriched["id"],
                "name": enriched["name"],
                "school": enriched["school"],
                "code": enriched["code"],
                "term": enriched["term"],
                "status": enriched["status"],
                "statusLabel": enriched["statusLabel"],
                "staffName": person.get("name", ""),
            },
            "items": items,
            "itemsCount": len(items),
            "storedCount": stored_count,
            "returnedCount": sum(
                1 for i in items if i["status"] == "egasiga_berildi"
            ),
            "closedCount": sum(1 for i in items if i["status"] == "yopiq"),
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "kindCounts": self._kind_counts(items),
            "statusCounts": self._status_counts(items),
        }

    def staff_desk(self, staff: dict[str, Any]) -> dict[str, Any]:
        desks = self.desks_for_staff(staff["id"])
        payload = []
        for desk in desks:
            items = [self._enrich_item(i) for i in self._sorted_items(desk["id"])]
            stored_count = sum(1 for i in items if i["isStored"])
            enriched = self._enrich_desk(desk)
            payload.append(
                {
                    **enriched,
                    "items": items,
                    "itemsCount": len(items),
                    "storedCount": stored_count,
                    "returnedCount": sum(
                        1 for i in items if i["status"] == "egasiga_berildi"
                    ),
                    "closedCount": sum(1 for i in items if i["status"] == "yopiq"),
                    "kindCounts": self._kind_counts(items),
                    "statusCounts": self._status_counts(items),
                }
            )
        return {
            "staff": staff,
            "desks": payload,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
