"""In-memory store for YUKLAMA — o‘qituvchi dars yuklamasi."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


SUBJECTS = [
    "matematika",
    "ona_tili",
    "ingliz",
    "tarix",
    "fizika",
    "kimyo",
    "biologiya",
    "informatika",
    "jismoniy",
    "boshqa",
]

SUBJECT_LABELS = {
    "matematika": "Matematika",
    "ona_tili": "Ona tili",
    "ingliz": "Ingliz tili",
    "tarix": "Tarix",
    "fizika": "Fizika",
    "kimyo": "Kimyo",
    "biologiya": "Biologiya",
    "informatika": "Informatika",
    "jismoniy": "Jismoniy tarbiya",
    "boshqa": "Boshqa",
}

STATUSES = [
    "reja",
    "tasdiqlangan",
    "qayta_korib",
    "arxiv",
]

STATUS_LABELS = {
    "reja": "Reja",
    "tasdiqlangan": "Tasdiqlangan",
    "qayta_korib": "Qayta ko‘rib",
    "arxiv": "Arxiv",
}

# Bir stavka uchun haftalik me’yoriy soat (o‘zbek maktablari uchun soddalashtirilgan)
DEFAULT_STAVKA_HOURS = 18.0


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _norm_number(value: str) -> str:
    clean = (value or "").strip()
    if len(clean) < 1:
        raise ValueError("Yuklama raqami kerak")
    if len(clean) > 40:
        raise ValueError("Yuklama raqami 40 belgidan oshmasin")
    return clean


def _next_load_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"Y-{seq:02d}/26"


def _parse_hours(value: float | int | str, *, field: str = "Soat") -> float:
    try:
        hours = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field}: raqam kerak") from exc
    if hours < 0.5 or hours > 40:
        raise ValueError(f"{field}: 0.5–40 oralig‘ida")
    return round(hours, 1)


def _load_pct(weekly: float, stavka: float) -> float:
    if stavka <= 0:
        return 0.0
    return round((weekly / stavka) * 100, 1)


class Store:
    def __init__(self) -> None:
        self.staff: dict[str, dict[str, Any]] = {}
        self.panels: dict[str, dict[str, Any]] = {}
        self.loads: dict[str, dict[str, Any]] = {}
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
        panel_id = str(uuid.uuid4())
        self.panels[panel_id] = {
            "id": panel_id,
            "name": "1-son maktab yuklama paneli",
            "school": "1-son maktab",
            "code": "7AYKLM",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "Y-01/26",
                "teacherName": "Aziza Karimova",
                "subject": "matematika",
                "className": "7-A, 8-B",
                "weeklyHours": 22.0,
                "stavkaHours": 18.0,
                "status": "qayta_korib",
                "contact": "+998901110011",
                "note": "Ikki sinf bo‘yicha qo‘shimcha soat — stavkadan yuqori.",
                "action": "",
            },
            {
                "number": "Y-02/26",
                "teacherName": "Jasur Aliyev",
                "subject": "jismoniy",
                "className": "5–9 sinflar",
                "weeklyHours": 18.0,
                "stavkaHours": 18.0,
                "status": "tasdiqlangan",
                "contact": "+998907770022",
                "note": "To‘liq stavka, sport zalida.",
                "action": "Direktor o‘rinbosari tasdiqladi.",
            },
            {
                "number": "Y-03/26",
                "teacherName": "Nilufar Saidova",
                "subject": "ona_tili",
                "className": "6-A",
                "weeklyHours": 12.0,
                "stavkaHours": 18.0,
                "status": "reja",
                "contact": "+998933330033",
                "note": "Yarim stavka — qo‘shimcha guruh kerak.",
                "action": "",
            },
            {
                "number": "Y-04/26",
                "teacherName": "Olim Hasanov",
                "subject": "informatika",
                "className": "9-A, 9-B, 10-A",
                "weeklyHours": 20.0,
                "stavkaHours": 18.0,
                "status": "tasdiqlangan",
                "contact": "olim@maktab.uz",
                "note": "Kompyuter sinfi bandligi hisobga olindi.",
                "action": "Kabinet 12 ga biriktirildi.",
            },
            {
                "number": "Y-05/26",
                "teacherName": "Madina Yusupova",
                "subject": "ingliz",
                "className": "8-A",
                "weeklyHours": 9.0,
                "stavkaHours": 18.0,
                "status": "reja",
                "contact": "+998944440044",
                "note": "Yangi o‘qituvchi — soatlar to‘ldiriladi.",
                "action": "",
            },
            {
                "number": "Y-06/26",
                "teacherName": "Nodira",
                "subject": "tarix",
                "className": "11-A",
                "weeklyHours": 6.0,
                "stavkaHours": 18.0,
                "status": "arxiv",
                "contact": "nodira@maktab.uz",
                "note": "Eski reja — yangi o‘quv yiliga ko‘chirildi.",
                "action": "Arxiv — yangi panelga o‘tkazildi.",
            },
        ]
        for item in samples:
            lid = str(uuid.uuid4())
            now = _now().isoformat()
            self.loads[lid] = {
                "id": lid,
                "panelId": panel_id,
                "number": item["number"],
                "teacherName": item["teacherName"],
                "subject": item["subject"],
                "className": item["className"],
                "weeklyHours": item["weeklyHours"],
                "stavkaHours": item["stavkaHours"],
                "status": item["status"],
                "contact": item["contact"],
                "note": item["note"],
                "action": item["action"],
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

    def create_panel(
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
            raise ValueError("Panel va maktab nomi kerak")
        pid = str(uuid.uuid4())
        code = _code()
        while self.panel_by_code(code):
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
        self.panels[pid] = row
        return self._enrich_panel(row)

    def panels_for_staff(self, staff_id: str) -> list[dict[str, Any]]:
        return [p for p in self.panels.values() if p["staffId"] == staff_id]

    def panel_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.panels.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_loads(self, panel_id: str) -> list[dict[str, Any]]:
        rows = [r for r in self.loads.values() if r["panelId"] == panel_id]
        status_rank = {
            "reja": 0,
            "qayta_korib": 1,
            "tasdiqlangan": 2,
            "arxiv": 3,
        }
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                -float(r["weeklyHours"]),
                r["number"].lower(),
            ),
        )
        return rows

    def _enrich_panel(self, panel: dict[str, Any]) -> dict[str, Any]:
        return {
            **panel,
            "statusLabel": "Ochiq" if panel["status"] == "ochiq" else panel["status"],
        }

    def _enrich_load(
        self,
        load: dict[str, Any],
        *,
        public: bool = False,
    ) -> dict[str, Any]:
        subject = load.get("subject") or "boshqa"
        status = load.get("status") or "reja"
        weekly = float(load.get("weeklyHours") or 0)
        stavka = float(load.get("stavkaHours") or DEFAULT_STAVKA_HOURS)
        pct = _load_pct(weekly, stavka)
        base = {
            **load,
            "subjectLabel": SUBJECT_LABELS.get(subject, subject),
            "statusLabel": STATUS_LABELS.get(status, status),
            "loadPct": pct,
            "isPlan": status == "reja",
            "isApproved": status == "tasdiqlangan",
            "isReview": status == "qayta_korib",
            "isArchived": status == "arxiv",
            "isOpen": status in ("reja", "qayta_korib"),
            "isOverload": weekly > stavka,
            "isUnderload": weekly < stavka * 0.7,
            "isBalanced": abs(weekly - stavka) < 0.05 or (
                weekly <= stavka and weekly >= stavka * 0.7
            ),
            "hasAction": bool((load.get("action") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def add_load_public(
        self,
        code: str,
        teacher_name: str,
        subject: str = "matematika",
        class_name: str = "",
        weekly_hours: float | int | str = 18,
        stavka_hours: float | int | str = DEFAULT_STAVKA_HOURS,
        contact: str = "",
        note: str = "",
        number: str = "",
    ) -> dict[str, Any]:
        panel = self.panel_by_code(code)
        if not panel:
            raise ValueError("Panel kodi topilmadi")
        if panel["status"] != "ochiq":
            raise ValueError("Panel yopiq")

        existing = self._sorted_loads(panel["id"])
        clean_number = (
            _norm_number(number) if number.strip() else _next_load_number(existing)
        )
        clean_teacher = teacher_name.strip()
        clean_subject = subject.strip().lower()
        clean_class = class_name.strip()
        clean_weekly = _parse_hours(weekly_hours, field="Haftalik soat")
        clean_stavka = _parse_hours(stavka_hours, field="Stavka soati")
        clean_contact = contact.strip()
        clean_note = note.strip()

        if len(clean_teacher) < 2:
            raise ValueError("O‘qituvchi ismi kerak")
        if len(clean_teacher) > 80:
            raise ValueError("O‘qituvchi ismi 80 belgidan oshmasin")
        if clean_subject not in SUBJECTS:
            raise ValueError(
                "Fan: matematika / ona_tili / ingliz / tarix / fizika / "
                "kimyo / biologiya / informatika / jismoniy / boshqa"
            )
        if len(clean_class) < 1:
            raise ValueError("Sinf / guruh kerak")
        if len(clean_class) > 80:
            raise ValueError("Sinf nomi 80 belgidan oshmasin")
        if len(clean_contact) < 5:
            raise ValueError("Aloqa (telefon yoki email) kerak")
        if len(clean_contact) > 80:
            raise ValueError("Aloqa 80 belgidan oshmasin")
        if len(clean_note) < 3:
            raise ValueError("Izoh kamida 3 belgi")
        if len(clean_note) > 800:
            raise ValueError("Izoh 800 belgidan oshmasin")

        for existing_row in self.loads.values():
            if (
                existing_row["panelId"] == panel["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu yuklama raqami allaqachon bor")

        lid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": lid,
            "panelId": panel["id"],
            "number": clean_number,
            "teacherName": clean_teacher,
            "subject": clean_subject,
            "className": clean_class,
            "weeklyHours": clean_weekly,
            "stavkaHours": clean_stavka,
            "status": "reja",
            "contact": clean_contact,
            "note": clean_note,
            "action": "",
            "createdAt": now,
            "updatedAt": now,
        }
        self.loads[lid] = row
        return self._enrich_load(row, public=True)

    def add_load_staff(
        self,
        staff: dict[str, Any],
        panel_id: str,
        teacher_name: str,
        subject: str = "matematika",
        class_name: str = "",
        weekly_hours: float | int | str = 18,
        stavka_hours: float | int | str = DEFAULT_STAVKA_HOURS,
        contact: str = "",
        note: str = "",
        number: str = "",
        status: str = "reja",
    ) -> dict[str, Any]:
        panel = self.panels.get(panel_id)
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Panel topilmadi yoki ruxsat yo‘q")

        result = self.add_load_public(
            panel["code"],
            teacher_name,
            subject,
            class_name,
            weekly_hours,
            stavka_hours,
            contact,
            note,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: reja / tasdiqlangan / qayta_korib / arxiv"
            )
        load = self.loads[result["id"]]
        load["status"] = clean_status
        load["updatedAt"] = _now().isoformat()
        return self._enrich_load(load)

    def set_load_status(
        self,
        staff: dict[str, Any],
        load_id: str,
        status: str,
        action: str | None = None,
    ) -> dict[str, Any]:
        load = self.loads.get(load_id)
        if not load:
            raise ValueError("Yuklama topilmadi")
        panel = self.panels.get(load["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: reja / tasdiqlangan / qayta_korib / arxiv"
            )
        load["status"] = clean_status
        if action is not None:
            clean_action = action.strip()
            if len(clean_action) > 600:
                raise ValueError("Izoh matni 600 belgidan oshmasin")
            load["action"] = clean_action
        load["updatedAt"] = _now().isoformat()
        return self._enrich_load(load)

    def delete_load(self, staff: dict[str, Any], load_id: str) -> None:
        load = self.loads.get(load_id)
        if not load:
            raise ValueError("Yuklama topilmadi")
        panel = self.panels.get(load["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.loads[load_id]

    def _subject_counts(self, loads: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in SUBJECTS}
        for load in loads:
            counts[load["subject"]] = counts.get(load["subject"], 0) + 1
        return counts

    def _status_counts(self, loads: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for load in loads:
            counts[load["status"]] = counts.get(load["status"], 0) + 1
        return counts

    def _counts(self, loads: list[dict[str, Any]]) -> dict[str, Any]:
        total_hours = round(sum(float(r["weeklyHours"]) for r in loads), 1)
        overload = sum(
            1
            for r in loads
            if float(r["weeklyHours"]) > float(r["stavkaHours"])
        )
        underload = sum(
            1
            for r in loads
            if float(r["weeklyHours"]) < float(r["stavkaHours"]) * 0.7
        )
        pcts = [
            _load_pct(float(r["weeklyHours"]), float(r["stavkaHours"]))
            for r in loads
        ]
        avg_pct = round(sum(pcts) / len(pcts), 1) if pcts else 0.0
        return {
            "loadsCount": len(loads),
            "planCount": sum(1 for r in loads if r["status"] == "reja"),
            "approvedCount": sum(
                1 for r in loads if r["status"] == "tasdiqlangan"
            ),
            "reviewCount": sum(1 for r in loads if r["status"] == "qayta_korib"),
            "archivedCount": sum(1 for r in loads if r["status"] == "arxiv"),
            "totalHours": total_hours,
            "overloadCount": overload,
            "underloadCount": underload,
            "averageLoadPct": avg_pct,
        }

    def public_panel_view(self, code: str) -> dict[str, Any] | None:
        panel = self.panel_by_code(code)
        if not panel:
            return None
        person = self.staff.get(panel.get("staffId", ""), {})
        raw = [
            r
            for r in self._sorted_loads(panel["id"])
            if r["status"] != "arxiv"
        ]
        loads = [self._enrich_load(r, public=True) for r in raw]
        enriched = self._enrich_panel(panel)
        return {
            "panel": {
                "id": enriched["id"],
                "name": enriched["name"],
                "school": enriched["school"],
                "code": enriched["code"],
                "term": enriched["term"],
                "status": enriched["status"],
                "statusLabel": enriched["statusLabel"],
                "staffName": person.get("name", ""),
            },
            "loads": loads,
            **self._counts(loads),
            "subjects": SUBJECTS,
            "subjectLabels": SUBJECT_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "subjectCounts": self._subject_counts(loads),
            "statusCounts": self._status_counts(loads),
            "defaultStavkaHours": DEFAULT_STAVKA_HOURS,
        }

    def staff_panels(self, staff: dict[str, Any]) -> dict[str, Any]:
        panels = self.panels_for_staff(staff["id"])
        payload = []
        for panel in panels:
            loads = [
                self._enrich_load(r) for r in self._sorted_loads(panel["id"])
            ]
            enriched = self._enrich_panel(panel)
            payload.append(
                {
                    **enriched,
                    "loads": loads,
                    **self._counts(loads),
                    "subjectCounts": self._subject_counts(loads),
                    "statusCounts": self._status_counts(loads),
                }
            )
        return {
            "staff": staff,
            "panels": payload,
            "subjects": SUBJECTS,
            "subjectLabels": SUBJECT_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "defaultStavkaHours": DEFAULT_STAVKA_HOURS,
        }


store = Store()
