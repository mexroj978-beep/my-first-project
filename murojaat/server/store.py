"""In-memory store for MUROJAAT — maktab murojaat portali."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


KINDS = [
    "shikoyat",
    "taklif",
    "ariza",
    "maqtov",
    "texnik",
    "ovqatlanish",
    "xavfsizlik",
    "boshqa",
]

KIND_LABELS = {
    "shikoyat": "Shikoyat",
    "taklif": "Taklif",
    "ariza": "Ariza",
    "maqtov": "Maqtov",
    "texnik": "Texnik",
    "ovqatlanish": "Ovqatlanish",
    "xavfsizlik": "Xavfsizlik",
    "boshqa": "Boshqa",
}

PRIORITIES = [
    "past",
    "oddiy",
    "yuqori",
    "shoshilinch",
]

PRIORITY_LABELS = {
    "past": "Past",
    "oddiy": "Oddiy",
    "yuqori": "Yuqori",
    "shoshilinch": "Shoshilinch",
}

STATUSES = [
    "yangi",
    "korib_chiqilmoqda",
    "javob_berildi",
    "yechildi",
    "rad_etildi",
    "arxiv",
]

STATUS_LABELS = {
    "yangi": "Yangi",
    "korib_chiqilmoqda": "Ko‘rib chiqilmoqda",
    "javob_berildi": "Javob berildi",
    "yechildi": "Yechildi",
    "rad_etildi": "Rad etildi",
    "arxiv": "Arxiv",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _norm_number(value: str) -> str:
    clean = (value or "").strip()
    if len(clean) < 1:
        raise ValueError("Murojaat raqami kerak")
    if len(clean) > 40:
        raise ValueError("Murojaat raqami 40 belgidan oshmasin")
    return clean


def _next_ticket_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"M-{seq:02d}/26"


class Store:
    def __init__(self) -> None:
        self.staff: dict[str, dict[str, Any]] = {}
        self.portals: dict[str, dict[str, Any]] = {}
        self.tickets: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> staff_id
        self._seed()

    def _seed(self) -> None:
        staff_id = str(uuid.uuid4())
        self.staff[staff_id] = {
            "id": staff_id,
            "name": "Dilnoza Rahimova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        portal_id = str(uuid.uuid4())
        self.portals[portal_id] = {
            "id": portal_id,
            "name": "1-son maktab murojaatlari",
            "school": "1-son maktab",
            "code": "7AMRJT",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "M-01/26",
                "title": "Oshxonada navbat uzun",
                "kind": "ovqatlanish",
                "priority": "yuqori",
                "status": "korib_chiqilmoqda",
                "authorName": "Aziza Karimova",
                "contact": "+998901110011",
                "body": "Tushlikda 7–8 sinflar bir vaqtda keladi, navbat 25 daqiqagacha cho‘ziladi.",
                "reply": "",
            },
            {
                "number": "M-02/26",
                "title": "Sport zalini kechki mashg‘ulot uchun ochish",
                "kind": "taklif",
                "priority": "oddiy",
                "status": "javob_berildi",
                "authorName": "Jasur Aliyev",
                "contact": "+998907770022",
                "body": "Voleybol to‘garagi uchun haftada ikki kun 17:00–18:30 so‘raymiz.",
                "reply": "Juma va shanba kunlari ochiq — ro‘yxatdan o‘ting.",
            },
            {
                "number": "M-03/26",
                "title": "Hovlida yorit manba yo‘q",
                "kind": "xavfsizlik",
                "priority": "shoshilinch",
                "status": "yangi",
                "authorName": "Nilufar Saidova",
                "contact": "+998933330033",
                "body": "Asosiy chiqish yonidagi chiroq ishlamayapti, kechqurun xavfli.",
                "reply": "",
            },
            {
                "number": "M-04/26",
                "title": "Matematika o‘qituvchisiga minnatdorchilik",
                "kind": "maqtov",
                "priority": "past",
                "status": "yechildi",
                "authorName": "Ota-ona kengashi",
                "contact": "otaona@maktab.uz",
                "body": "7-A sinf uchun qo‘shimcha mashg‘ulotlar juda foydali bo‘ldi.",
                "reply": "Rahmat — o‘qituvchiga yetkazildi.",
            },
            {
                "number": "M-05/26",
                "title": "Wi‑Fi sinfda ishlamayapti",
                "kind": "texnik",
                "priority": "yuqori",
                "status": "rad_etildi",
                "authorName": "8-B sinf",
                "contact": "8b@maktab.uz",
                "body": "Darsda planşetlar tarmoqqa ulanmayapti.",
                "reply": "Sinfdagi router ta’mirga olingan; vaqtinchalik mobil hotspot.",
            },
            {
                "number": "M-06/26",
                "title": "Kutubxonaga yangi kitoblar",
                "kind": "ariza",
                "priority": "oddiy",
                "status": "arxiv",
                "authorName": "Nodira",
                "contact": "+998944440044",
                "body": "Adabiyot bo‘limiga zamonaviy o‘zbek romanlari kerak.",
                "reply": "Arxiv — byudjet rejasiga kiritildi.",
            },
        ]
        for item in samples:
            tid = str(uuid.uuid4())
            now = _now().isoformat()
            self.tickets[tid] = {
                "id": tid,
                "portalId": portal_id,
                "number": item["number"],
                "title": item["title"],
                "kind": item["kind"],
                "priority": item["priority"],
                "status": item["status"],
                "authorName": item["authorName"],
                "contact": item["contact"],
                "body": item["body"],
                "reply": item["reply"],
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

    def create_portal(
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
            raise ValueError("Portal va maktab nomi kerak")
        pid = str(uuid.uuid4())
        code = _code()
        while self.portal_by_code(code):
            code = _code()
        row = {
            "id": pid,
            "name": clean_name,
            "school": clean_school,
            "code": code,
            "term": clean_term,
            "status": "ochiq",
            "staffId": staff["id"],
            "createdAt": _now().isoformat(),
        }
        self.portals[pid] = row
        return self._enrich_portal(row)

    def portals_for_staff(self, staff_id: str) -> list[dict[str, Any]]:
        return [p for p in self.portals.values() if p["staffId"] == staff_id]

    def portal_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.portals.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_tickets(self, portal_id: str) -> list[dict[str, Any]]:
        rows = [t for t in self.tickets.values() if t["portalId"] == portal_id]
        status_rank = {
            "shoshilinch": -1,  # unused; priority handled below
            "yangi": 0,
            "korib_chiqilmoqda": 1,
            "javob_berildi": 2,
            "yechildi": 3,
            "rad_etildi": 4,
            "arxiv": 5,
        }
        priority_rank = {
            "shoshilinch": 0,
            "yuqori": 1,
            "oddiy": 2,
            "past": 3,
        }
        rows.sort(
            key=lambda t: (
                status_rank.get(t["status"], 9),
                priority_rank.get(t["priority"], 9),
                t["number"].lower(),
            ),
        )
        return rows

    def _enrich_portal(self, portal: dict[str, Any]) -> dict[str, Any]:
        return {
            **portal,
            "statusLabel": "Ochiq" if portal["status"] == "ochiq" else portal["status"],
        }

    def _enrich_ticket(
        self,
        ticket: dict[str, Any],
        *,
        public: bool = False,
    ) -> dict[str, Any]:
        kind = ticket.get("kind") or "boshqa"
        priority = ticket.get("priority") or "oddiy"
        status = ticket.get("status") or "yangi"
        base = {
            **ticket,
            "kindLabel": KIND_LABELS.get(kind, kind),
            "priorityLabel": PRIORITY_LABELS.get(priority, priority),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isNew": status == "yangi",
            "isInReview": status == "korib_chiqilmoqda",
            "isReplied": status == "javob_berildi",
            "isResolved": status == "yechildi",
            "isRejected": status == "rad_etildi",
            "isArchived": status == "arxiv",
            "isOpen": status in ("yangi", "korib_chiqilmoqda", "javob_berildi"),
            "isUrgent": priority == "shoshilinch",
            "hasReply": bool((ticket.get("reply") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def add_ticket_public(
        self,
        code: str,
        title: str,
        kind: str = "shikoyat",
        priority: str = "oddiy",
        author_name: str = "",
        contact: str = "",
        body: str = "",
        number: str = "",
    ) -> dict[str, Any]:
        portal = self.portal_by_code(code)
        if not portal:
            raise ValueError("Portal kodi topilmadi")
        if portal["status"] != "ochiq":
            raise ValueError("Portal yopiq")

        existing = self._sorted_tickets(portal["id"])
        clean_number = _norm_number(number) if number.strip() else _next_ticket_number(existing)
        clean_title = title.strip()
        clean_kind = kind.strip().lower()
        clean_priority = priority.strip().lower()
        clean_author = author_name.strip()
        clean_contact = contact.strip()
        clean_body = body.strip()

        if len(clean_title) < 2:
            raise ValueError("Mavzu juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Tur: shikoyat / taklif / ariza / maqtov / "
                "texnik / ovqatlanish / xavfsizlik / boshqa"
            )
        if clean_priority not in PRIORITIES:
            raise ValueError("Ustuvorlik: past / oddiy / yuqori / shoshilinch")
        if len(clean_author) < 2:
            raise ValueError("Muallif ismi kerak")
        if len(clean_author) > 80:
            raise ValueError("Muallif ismi 80 belgidan oshmasin")
        if len(clean_contact) < 5:
            raise ValueError("Aloqa (telefon yoki email) kerak")
        if len(clean_contact) > 80:
            raise ValueError("Aloqa 80 belgidan oshmasin")
        if len(clean_body) < 5:
            raise ValueError("Murojaat matni kamida 5 belgi")
        if len(clean_body) > 800:
            raise ValueError("Murojaat matni 800 belgidan oshmasin")

        for existing_row in self.tickets.values():
            if (
                existing_row["portalId"] == portal["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu murojaat raqami allaqachon bor")

        tid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": tid,
            "portalId": portal["id"],
            "number": clean_number,
            "title": clean_title,
            "kind": clean_kind,
            "priority": clean_priority,
            "status": "yangi",
            "authorName": clean_author,
            "contact": clean_contact,
            "body": clean_body,
            "reply": "",
            "createdAt": now,
            "updatedAt": now,
        }
        self.tickets[tid] = row
        return self._enrich_ticket(row, public=True)

    def add_ticket_staff(
        self,
        staff: dict[str, Any],
        portal_id: str,
        title: str,
        kind: str = "shikoyat",
        priority: str = "oddiy",
        author_name: str = "",
        contact: str = "",
        body: str = "",
        number: str = "",
        status: str = "yangi",
    ) -> dict[str, Any]:
        portal = self.portals.get(portal_id)
        if not portal or portal["staffId"] != staff["id"]:
            raise ValueError("Portal topilmadi yoki ruxsat yo‘q")

        # Reuse public validation via temporary code path
        result = self.add_ticket_public(
            portal["code"],
            title,
            kind,
            priority,
            author_name,
            contact,
            body,
            number,
        )
        # Staff may set initial status
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / korib_chiqilmoqda / javob_berildi / "
                "yechildi / rad_etildi / arxiv"
            )
        ticket = self.tickets[result["id"]]
        ticket["status"] = clean_status
        ticket["updatedAt"] = _now().isoformat()
        return self._enrich_ticket(ticket)

    def set_ticket_status(
        self,
        staff: dict[str, Any],
        ticket_id: str,
        status: str,
        reply: str | None = None,
    ) -> dict[str, Any]:
        ticket = self.tickets.get(ticket_id)
        if not ticket:
            raise ValueError("Murojaat topilmadi")
        portal = self.portals.get(ticket["portalId"])
        if not portal or portal["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / korib_chiqilmoqda / javob_berildi / "
                "yechildi / rad_etildi / arxiv"
            )
        ticket["status"] = clean_status
        if reply is not None:
            clean_reply = reply.strip()
            if len(clean_reply) > 600:
                raise ValueError("Javob 600 belgidan oshmasin")
            ticket["reply"] = clean_reply
        ticket["updatedAt"] = _now().isoformat()
        return self._enrich_ticket(ticket)

    def delete_ticket(self, staff: dict[str, Any], ticket_id: str) -> None:
        ticket = self.tickets.get(ticket_id)
        if not ticket:
            raise ValueError("Murojaat topilmadi")
        portal = self.portals.get(ticket["portalId"])
        if not portal or portal["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.tickets[ticket_id]

    def _kind_counts(self, tickets: list[dict[str, Any]]) -> dict[str, int]:
        counts = {k: 0 for k in KINDS}
        for ticket in tickets:
            counts[ticket["kind"]] = counts.get(ticket["kind"], 0) + 1
        return counts

    def _priority_counts(self, tickets: list[dict[str, Any]]) -> dict[str, int]:
        counts = {p: 0 for p in PRIORITIES}
        for ticket in tickets:
            counts[ticket["priority"]] = counts.get(ticket["priority"], 0) + 1
        return counts

    def _status_counts(self, tickets: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for ticket in tickets:
            counts[ticket["status"]] = counts.get(ticket["status"], 0) + 1
        return counts

    def _counts(self, tickets: list[dict[str, Any]]) -> dict[str, int]:
        return {
            "ticketsCount": len(tickets),
            "newCount": sum(1 for t in tickets if t["status"] == "yangi"),
            "inReviewCount": sum(
                1 for t in tickets if t["status"] == "korib_chiqilmoqda"
            ),
            "repliedCount": sum(
                1 for t in tickets if t["status"] == "javob_berildi"
            ),
            "resolvedCount": sum(1 for t in tickets if t["status"] == "yechildi"),
            "rejectedCount": sum(
                1 for t in tickets if t["status"] == "rad_etildi"
            ),
            "archivedCount": sum(1 for t in tickets if t["status"] == "arxiv"),
            "urgentCount": sum(
                1 for t in tickets if t["priority"] == "shoshilinch"
            ),
        }

    def public_portal_view(self, code: str) -> dict[str, Any] | None:
        portal = self.portal_by_code(code)
        if not portal:
            return None
        person = self.staff.get(portal.get("staffId", ""), {})
        # Public: hide archived tickets; hide contact
        raw = [
            t
            for t in self._sorted_tickets(portal["id"])
            if t["status"] != "arxiv"
        ]
        tickets = [self._enrich_ticket(t, public=True) for t in raw]
        enriched = self._enrich_portal(portal)
        return {
            "portal": {
                "id": enriched["id"],
                "name": enriched["name"],
                "school": enriched["school"],
                "code": enriched["code"],
                "term": enriched["term"],
                "status": enriched["status"],
                "statusLabel": enriched["statusLabel"],
                "staffName": person.get("name", ""),
            },
            "tickets": tickets,
            **self._counts(tickets),
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "priorities": PRIORITIES,
            "priorityLabels": PRIORITY_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "kindCounts": self._kind_counts(tickets),
            "priorityCounts": self._priority_counts(tickets),
            "statusCounts": self._status_counts(tickets),
        }

    def staff_portals(self, staff: dict[str, Any]) -> dict[str, Any]:
        portals = self.portals_for_staff(staff["id"])
        payload = []
        for portal in portals:
            tickets = [
                self._enrich_ticket(t)
                for t in self._sorted_tickets(portal["id"])
            ]
            enriched = self._enrich_portal(portal)
            payload.append(
                {
                    **enriched,
                    "tickets": tickets,
                    **self._counts(tickets),
                    "kindCounts": self._kind_counts(tickets),
                    "priorityCounts": self._priority_counts(tickets),
                    "statusCounts": self._status_counts(tickets),
                }
            )
        return {
            "staff": staff,
            "portals": payload,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "priorities": PRIORITIES,
            "priorityLabels": PRIORITY_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
