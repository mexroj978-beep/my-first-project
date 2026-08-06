"""In-memory store for KPI — maktab xizmat KPI paneli."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


DOMAINS = [
    "davomat",
    "sifat_talim",
    "xavfsizlik",
    "ovqatlanish",
    "muloqot",
    "moliya",
    "infra",
    "boshqa",
]

DOMAIN_LABELS = {
    "davomat": "Davomat",
    "sifat_talim": "Ta’lim sifati",
    "xavfsizlik": "Xavfsizlik",
    "ovqatlanish": "Ovqatlanish",
    "muloqot": "Muloqot",
    "moliya": "Moliya",
    "infra": "Infratuzilma",
    "boshqa": "Boshqa",
}

DIRECTIONS = ["yuqori_yaxshi", "past_yaxshi"]

DIRECTION_LABELS = {
    "yuqori_yaxshi": "Yuqori — yaxshi",
    "past_yaxshi": "Past — yaxshi",
}

RAGS = ["yashil", "sariq", "qizil"]

RAG_LABELS = {
    "yashil": "Yashil",
    "sariq": "Sariq",
    "qizil": "Qizil",
}

STATUSES = [
    "yangi",
    "kuzatilmoqda",
    "maqsadga_yetdi",
    "ogohlantirish",
    "kritik",
    "arxiv",
]

STATUS_LABELS = {
    "yangi": "Yangi",
    "kuzatilmoqda": "Kuzatilmoqda",
    "maqsadga_yetdi": "Maqsadga yetdi",
    "ogohlantirish": "Ogohlantirish",
    "kritik": "Kritik",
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
        raise ValueError("KPI raqami kerak")
    if len(clean) > 40:
        raise ValueError("KPI raqami 40 belgidan oshmasin")
    return clean


def _next_kpi_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"K-{seq:02d}/26"


def _parse_float(value: int | float | str, label: str) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{label} son bo‘lishi kerak") from exc
    if number < 0:
        raise ValueError(f"{label} manfiy bo‘lmasin")
    if number > 1_000_000_000:
        raise ValueError(f"{label} juda katta")
    return round(number, 4)


def achievement_pct(target: float, actual: float, direction: str) -> float | None:
    if target <= 0:
        return None
    if direction == "past_yaxshi":
        # Lower actual is better: 100% when actual <= target
        if actual <= 0 and target <= 0:
            return 100.0
        ratio = target / actual if actual > 0 else 200.0
        return round(min(ratio * 100, 200.0), 1)
    return round(min((actual / target) * 100, 200.0), 1)


def rag_from_pct(pct: float | None) -> str:
    if pct is None:
        return "sariq"
    if pct >= 100:
        return "yashil"
    if pct >= 80:
        return "sariq"
    return "qizil"


class Store:
    def __init__(self) -> None:
        self.coordinators: dict[str, dict[str, Any]] = {}
        self.boards: dict[str, dict[str, Any]] = {}
        self.kpis: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}
        self._seed()

    def _seed(self) -> None:
        cid = str(uuid.uuid4())
        self.coordinators[cid] = {
            "id": cid,
            "name": "Jasur Karimov",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        board_id = str(uuid.uuid4())
        self.boards[board_id] = {
            "id": board_id,
            "name": "1-son maktab xizmat KPI",
            "school": "1-son maktab",
            "code": "7AKPI",
            "term": "2025–2026",
            "status": "ochiq",
            "coordinatorId": cid,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "K-01/26",
                "title": "O‘quvchilar kunlik davomati",
                "domain": "davomat",
                "direction": "yuqori_yaxshi",
                "unit": "%",
                "target": 95,
                "actual": 92.5,
                "period": "Mart 2026",
                "status": "kuzatilmoqda",
                "ownerName": "Sinf rahbarlari",
                "contact": "+998901110011",
                "note": "Qish kasalliklari tufayli biroz past.",
                "action": "Ota-onalarga ertalab eslatma yuborish.",
            },
            {
                "number": "K-02/26",
                "title": "Nazorat ishlari o‘rtacha bali",
                "domain": "sifat_talim",
                "direction": "yuqori_yaxshi",
                "unit": "ball",
                "target": 4.0,
                "actual": 4.2,
                "period": "2-chorak",
                "status": "maqsadga_yetdi",
                "ownerName": "O‘quv bo‘limi",
                "contact": "oqiv@maktab.uz",
                "note": "Matematika va ona tili yaxshi o‘sdi.",
                "action": "Yutuqni saqlash — mentorlik davom etadi.",
            },
            {
                "number": "K-03/26",
                "title": "Turniket nosozliklari",
                "domain": "xavfsizlik",
                "direction": "past_yaxshi",
                "unit": "marta",
                "target": 2,
                "actual": 5,
                "period": "Mart 2026",
                "status": "kritik",
                "ownerName": "IT / muhofaza",
                "contact": "+998933330033",
                "note": "GATE_IN_01 uch marta to‘xtadi.",
                "action": "Servis shartnomasi yangilandi — texnik keladi.",
            },
            {
                "number": "K-04/26",
                "title": "Oshxona menyusi bajarilishi",
                "domain": "ovqatlanish",
                "direction": "yuqori_yaxshi",
                "unit": "%",
                "target": 98,
                "actual": 100,
                "period": "Mart 2026",
                "status": "maqsadga_yetdi",
                "ownerName": "Oshxona mudiri",
                "contact": "oshxona@maktab.uz",
                "note": "Barcha kunlik menyu rejadagidek.",
                "action": "",
            },
            {
                "number": "K-05/26",
                "title": "Ota-ona murojaatiga javob vaqti",
                "domain": "muloqot",
                "direction": "past_yaxshi",
                "unit": "soat",
                "target": 24,
                "actual": 30,
                "period": "Mart 2026",
                "status": "ogohlantirish",
                "ownerName": "Kantsleriya",
                "contact": "+998907770022",
                "note": "Ba’zi murojaatlar 2 kun kutdi.",
                "action": "Navbatchilik jadvali qayta taqsimlandi.",
            },
            {
                "number": "K-06/26",
                "title": "Obuna undiruvi",
                "domain": "moliya",
                "direction": "yuqori_yaxshi",
                "unit": "%",
                "target": 90,
                "actual": 88,
                "period": "1-chorak",
                "status": "arxiv",
                "ownerName": "Hisobchi",
                "contact": "moliya@maktab.uz",
                "note": "Chorak yopildi — arxiv.",
                "action": "Keyingi chorak uchun eslatma avtomatlashtirildi.",
            },
        ]
        for item in samples:
            kid = str(uuid.uuid4())
            now = _now().isoformat()
            pct = achievement_pct(item["target"], item["actual"], item["direction"])
            self.kpis[kid] = {
                "id": kid,
                "boardId": board_id,
                "number": item["number"],
                "title": item["title"],
                "domain": item["domain"],
                "direction": item["direction"],
                "unit": item["unit"],
                "target": float(item["target"]),
                "actual": float(item["actual"]),
                "achievementPct": pct,
                "rag": rag_from_pct(pct),
                "period": item["period"],
                "status": item["status"],
                "ownerName": item["ownerName"],
                "contact": item["contact"],
                "note": item["note"],
                "action": item["action"],
                "createdAt": now,
                "updatedAt": now,
            }

    def register_coordinator(self, name: str, phone: str) -> dict[str, Any]:
        clean_name = name.strip()
        clean_phone = phone.strip()
        if len(clean_name) < 2:
            raise ValueError("Ism juda qisqa")
        cid = str(uuid.uuid4())
        self.coordinators[cid] = {
            "id": cid,
            "name": clean_name,
            "phone": clean_phone,
            "createdAt": _now().isoformat(),
        }
        token = secrets.token_urlsafe(24)
        self.tokens[token] = cid
        return {"token": token, "coordinator": self.coordinators[cid]}

    def coordinator_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        cid = self.tokens.get(token)
        if not cid:
            return None
        return self.coordinators.get(cid)

    def create_board(
        self,
        coordinator: dict[str, Any],
        name: str,
        school: str,
        term: str = "",
    ) -> dict[str, Any]:
        clean_name = name.strip()
        clean_school = school.strip()
        clean_term = (term or "").strip()
        if len(clean_name) < 2 or len(clean_school) < 2:
            raise ValueError("Panel va maktab nomi kerak")
        bid = str(uuid.uuid4())
        code = _code()
        while self.board_by_code(code):
            code = _code()
        row = {
            "id": bid,
            "name": clean_name,
            "school": clean_school,
            "code": code,
            "term": clean_term,
            "status": "ochiq",
            "coordinatorId": coordinator["id"],
            "createdAt": _now().isoformat(),
        }
        self.boards[bid] = row
        return self._enrich_board(row)

    def boards_for_coordinator(self, coordinator_id: str) -> list[dict[str, Any]]:
        return [
            b for b in self.boards.values() if b["coordinatorId"] == coordinator_id
        ]

    def board_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.boards.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_kpis(self, board_id: str) -> list[dict[str, Any]]:
        rows = [k for k in self.kpis.values() if k["boardId"] == board_id]
        status_rank = {
            "yangi": 0,
            "kuzatilmoqda": 1,
            "ogohlantirish": 2,
            "kritik": 3,
            "maqsadga_yetdi": 4,
            "arxiv": 5,
        }
        rag_rank = {"qizil": 0, "sariq": 1, "yashil": 2}
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                rag_rank.get(r.get("rag", "sariq"), 9),
                r["number"].lower(),
            ),
        )
        return rows

    def _enrich_board(self, board: dict[str, Any]) -> dict[str, Any]:
        return {
            **board,
            "statusLabel": "Ochiq" if board["status"] == "ochiq" else board["status"],
        }

    def _enrich_kpi(
        self,
        kpi: dict[str, Any],
        *,
        public: bool = False,
    ) -> dict[str, Any]:
        domain = kpi.get("domain") or "boshqa"
        status = kpi.get("status") or "yangi"
        direction = kpi.get("direction") or "yuqori_yaxshi"
        rag = kpi.get("rag") or rag_from_pct(kpi.get("achievementPct"))
        base = {
            **kpi,
            "domainLabel": DOMAIN_LABELS.get(domain, domain),
            "directionLabel": DIRECTION_LABELS.get(direction, direction),
            "ragLabel": RAG_LABELS.get(rag, rag),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isNew": status == "yangi",
            "isWatching": status == "kuzatilmoqda",
            "isMet": status == "maqsadga_yetdi",
            "isWarning": status == "ogohlantirish",
            "isCritical": status == "kritik",
            "isArchived": status == "arxiv",
            "isOpen": status in ("yangi", "kuzatilmoqda", "ogohlantirish", "kritik"),
            "isGreen": rag == "yashil",
            "isAmber": rag == "sariq",
            "isRed": rag == "qizil",
            "hasAction": bool((kpi.get("action") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def _validate_kpi_fields(
        self,
        title: str,
        domain: str,
        direction: str,
        unit: str,
        target: float | int | str,
        actual: float | int | str,
        period: str,
        owner_name: str,
        contact: str,
        note: str,
    ) -> dict[str, Any]:
        clean_title = title.strip()
        clean_domain = domain.strip().lower()
        clean_direction = direction.strip().lower()
        clean_unit = unit.strip()
        clean_period = period.strip()
        clean_owner = owner_name.strip()
        clean_contact = contact.strip()
        clean_note = note.strip()
        clean_target = _parse_float(target, "Maqsad")
        clean_actual = _parse_float(actual, "Haqiqiy")

        if len(clean_title) < 2:
            raise ValueError("Mavzu juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_domain not in DOMAINS:
            raise ValueError(
                "Domen: davomat / sifat_talim / xavfsizlik / ovqatlanish / "
                "muloqot / moliya / infra / boshqa"
            )
        if clean_direction not in DIRECTIONS:
            raise ValueError("Yo‘nalish: yuqori_yaxshi / past_yaxshi")
        if len(clean_unit) < 1 or len(clean_unit) > 24:
            raise ValueError("Birlik 1–24 belgi")
        if len(clean_period) < 2 or len(clean_period) > 40:
            raise ValueError("Davr 2–40 belgi")
        if len(clean_owner) < 2:
            raise ValueError("Mas’ul ismi kerak")
        if len(clean_owner) > 80:
            raise ValueError("Mas’ul ismi 80 belgidan oshmasin")
        if len(clean_contact) < 5:
            raise ValueError("Aloqa (telefon yoki email) kerak")
        if len(clean_contact) > 80:
            raise ValueError("Aloqa 80 belgidan oshmasin")
        if len(clean_note) < 5:
            raise ValueError("Izoh kamida 5 belgi")
        if len(clean_note) > 800:
            raise ValueError("Izoh 800 belgidan oshmasin")
        if clean_target <= 0:
            raise ValueError("Maqsad 0 dan katta bo‘lsin")

        pct = achievement_pct(clean_target, clean_actual, clean_direction)
        return {
            "title": clean_title,
            "domain": clean_domain,
            "direction": clean_direction,
            "unit": clean_unit,
            "target": clean_target,
            "actual": clean_actual,
            "achievementPct": pct,
            "rag": rag_from_pct(pct),
            "period": clean_period,
            "ownerName": clean_owner,
            "contact": clean_contact,
            "note": clean_note,
        }

    def add_kpi_public(
        self,
        code: str,
        title: str,
        domain: str = "davomat",
        direction: str = "yuqori_yaxshi",
        unit: str = "%",
        target: float | int | str = 100,
        actual: float | int | str = 0,
        period: str = "",
        owner_name: str = "",
        contact: str = "",
        note: str = "",
        number: str = "",
    ) -> dict[str, Any]:
        board = self.board_by_code(code)
        if not board:
            raise ValueError("Panel kodi topilmadi")
        if board["status"] != "ochiq":
            raise ValueError("Panel yopiq")

        existing = self._sorted_kpis(board["id"])
        clean_number = (
            _norm_number(number) if number.strip() else _next_kpi_number(existing)
        )
        fields = self._validate_kpi_fields(
            title,
            domain,
            direction,
            unit,
            target,
            actual,
            period,
            owner_name,
            contact,
            note,
        )

        for existing_row in self.kpis.values():
            if (
                existing_row["boardId"] == board["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu KPI raqami allaqachon bor")

        kid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": kid,
            "boardId": board["id"],
            "number": clean_number,
            **fields,
            "status": "yangi",
            "action": "",
            "createdAt": now,
            "updatedAt": now,
        }
        self.kpis[kid] = row
        return self._enrich_kpi(row, public=True)

    def add_kpi_coordinator(
        self,
        coordinator: dict[str, Any],
        board_id: str,
        title: str,
        domain: str = "davomat",
        direction: str = "yuqori_yaxshi",
        unit: str = "%",
        target: float | int | str = 100,
        actual: float | int | str = 0,
        period: str = "",
        owner_name: str = "",
        contact: str = "",
        note: str = "",
        number: str = "",
        status: str = "yangi",
    ) -> dict[str, Any]:
        board = self.boards.get(board_id)
        if not board or board["coordinatorId"] != coordinator["id"]:
            raise ValueError("Panel topilmadi yoki ruxsat yo‘q")

        result = self.add_kpi_public(
            board["code"],
            title,
            domain,
            direction,
            unit,
            target,
            actual,
            period,
            owner_name,
            contact,
            note,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / kuzatilmoqda / maqsadga_yetdi / "
                "ogohlantirish / kritik / arxiv"
            )
        kpi = self.kpis[result["id"]]
        kpi["status"] = clean_status
        kpi["updatedAt"] = _now().isoformat()
        return self._enrich_kpi(kpi)

    def set_kpi_status(
        self,
        coordinator: dict[str, Any],
        kpi_id: str,
        status: str,
        action: str | None = None,
        actual: float | int | str | None = None,
    ) -> dict[str, Any]:
        kpi = self.kpis.get(kpi_id)
        if not kpi:
            raise ValueError("KPI topilmadi")
        board = self.boards.get(kpi["boardId"])
        if not board or board["coordinatorId"] != coordinator["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / kuzatilmoqda / maqsadga_yetdi / "
                "ogohlantirish / kritik / arxiv"
            )
        kpi["status"] = clean_status
        if action is not None:
            clean_action = action.strip()
            if len(clean_action) > 600:
                raise ValueError("Chora matni 600 belgidan oshmasin")
            kpi["action"] = clean_action
        if actual is not None:
            clean_actual = _parse_float(actual, "Haqiqiy")
            kpi["actual"] = clean_actual
            pct = achievement_pct(kpi["target"], clean_actual, kpi["direction"])
            kpi["achievementPct"] = pct
            kpi["rag"] = rag_from_pct(pct)
        kpi["updatedAt"] = _now().isoformat()
        return self._enrich_kpi(kpi)

    def delete_kpi(self, coordinator: dict[str, Any], kpi_id: str) -> None:
        kpi = self.kpis.get(kpi_id)
        if not kpi:
            raise ValueError("KPI topilmadi")
        board = self.boards.get(kpi["boardId"])
        if not board or board["coordinatorId"] != coordinator["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.kpis[kpi_id]

    def _domain_counts(self, kpis: list[dict[str, Any]]) -> dict[str, int]:
        counts = {d: 0 for d in DOMAINS}
        for item in kpis:
            counts[item["domain"]] = counts.get(item["domain"], 0) + 1
        return counts

    def _rag_counts(self, kpis: list[dict[str, Any]]) -> dict[str, int]:
        counts = {r: 0 for r in RAGS}
        for item in kpis:
            rag = item.get("rag") or rag_from_pct(item.get("achievementPct"))
            counts[rag] = counts.get(rag, 0) + 1
        return counts

    def _status_counts(self, kpis: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for item in kpis:
            counts[item["status"]] = counts.get(item["status"], 0) + 1
        return counts

    def _average_achievement(self, kpis: list[dict[str, Any]]) -> float | None:
        values = [
            float(k["achievementPct"])
            for k in kpis
            if k.get("achievementPct") is not None
        ]
        if not values:
            return None
        return round(sum(values) / len(values), 1)

    def _counts(self, kpis: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "kpisCount": len(kpis),
            "newCount": sum(1 for k in kpis if k["status"] == "yangi"),
            "watchingCount": sum(1 for k in kpis if k["status"] == "kuzatilmoqda"),
            "metCount": sum(1 for k in kpis if k["status"] == "maqsadga_yetdi"),
            "warningCount": sum(1 for k in kpis if k["status"] == "ogohlantirish"),
            "criticalCount": sum(1 for k in kpis if k["status"] == "kritik"),
            "archivedCount": sum(1 for k in kpis if k["status"] == "arxiv"),
            "greenCount": sum(1 for k in kpis if k.get("rag") == "yashil"),
            "amberCount": sum(1 for k in kpis if k.get("rag") == "sariq"),
            "redCount": sum(1 for k in kpis if k.get("rag") == "qizil"),
            "openCount": sum(
                1
                for k in kpis
                if k["status"] in ("yangi", "kuzatilmoqda", "ogohlantirish", "kritik")
            ),
            "averageAchievement": self._average_achievement(kpis),
        }

    def public_board_view(self, code: str) -> dict[str, Any] | None:
        board = self.board_by_code(code)
        if not board:
            return None
        person = self.coordinators.get(board.get("coordinatorId", ""), {})
        raw = [k for k in self._sorted_kpis(board["id"]) if k["status"] != "arxiv"]
        kpis = [self._enrich_kpi(k, public=True) for k in raw]
        enriched = self._enrich_board(board)
        return {
            "board": {
                "id": enriched["id"],
                "name": enriched["name"],
                "school": enriched["school"],
                "code": enriched["code"],
                "term": enriched["term"],
                "status": enriched["status"],
                "statusLabel": enriched["statusLabel"],
                "coordinatorName": person.get("name", ""),
            },
            "kpis": kpis,
            **self._counts(kpis),
            "domains": DOMAINS,
            "domainLabels": DOMAIN_LABELS,
            "directions": DIRECTIONS,
            "directionLabels": DIRECTION_LABELS,
            "rags": RAGS,
            "ragLabels": RAG_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "domainCounts": self._domain_counts(kpis),
            "ragCounts": self._rag_counts(kpis),
            "statusCounts": self._status_counts(kpis),
        }

    def coordinator_boards(self, coordinator: dict[str, Any]) -> dict[str, Any]:
        boards = self.boards_for_coordinator(coordinator["id"])
        payload = []
        for board in boards:
            kpis = [self._enrich_kpi(k) for k in self._sorted_kpis(board["id"])]
            enriched = self._enrich_board(board)
            payload.append(
                {
                    **enriched,
                    "kpis": kpis,
                    **self._counts(kpis),
                    "domainCounts": self._domain_counts(kpis),
                    "ragCounts": self._rag_counts(kpis),
                    "statusCounts": self._status_counts(kpis),
                }
            )
        return {
            "coordinator": coordinator,
            "boards": payload,
            "domains": DOMAINS,
            "domainLabels": DOMAIN_LABELS,
            "directions": DIRECTIONS,
            "directionLabels": DIRECTION_LABELS,
            "rags": RAGS,
            "ragLabels": RAG_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
