"""In-memory store for SIFAT — maktab xizmat sifati baholash."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


AREAS = [
    "oshxona",
    "tozalik",
    "dars",
    "kutubxona",
    "sport",
    "transport",
    "medpunkt",
    "boshqa",
]

AREA_LABELS = {
    "oshxona": "Oshxona",
    "tozalik": "Tozalik",
    "dars": "Dars sifati",
    "kutubxona": "Kutubxona",
    "sport": "Sport",
    "transport": "Transport",
    "medpunkt": "Medpunkt",
    "boshqa": "Boshqa",
}

SCORES = [1, 2, 3, 4, 5]

SCORE_LABELS = {
    1: "1 — Juda past",
    2: "2 — Past",
    3: "3 — O‘rtacha",
    4: "4 — Yaxshi",
    5: "5 — A’lo",
}

STATUSES = [
    "yangi",
    "korib_chiqilmoqda",
    "qabul_qilindi",
    "chora_korildi",
    "rad_etildi",
    "arxiv",
]

STATUS_LABELS = {
    "yangi": "Yangi",
    "korib_chiqilmoqda": "Ko‘rib chiqilmoqda",
    "qabul_qilindi": "Qabul qilindi",
    "chora_korildi": "Chora ko‘rildi",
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
        raise ValueError("Baho raqami kerak")
    if len(clean) > 40:
        raise ValueError("Baho raqami 40 belgidan oshmasin")
    return clean


def _next_review_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"S-{seq:02d}/26"


def _parse_score(score: int | str) -> int:
    try:
        value = int(score)
    except (TypeError, ValueError) as exc:
        raise ValueError("Ball: 1 / 2 / 3 / 4 / 5") from exc
    if value not in SCORES:
        raise ValueError("Ball: 1 / 2 / 3 / 4 / 5")
    return value


class Store:
    def __init__(self) -> None:
        self.staff: dict[str, dict[str, Any]] = {}
        self.panels: dict[str, dict[str, Any]] = {}
        self.reviews: dict[str, dict[str, Any]] = {}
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
            "name": "1-son maktab sifat paneli",
            "school": "1-son maktab",
            "code": "7ASIFT",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "S-01/26",
                "title": "Oshxona menyusi bir xil",
                "area": "oshxona",
                "score": 2,
                "status": "korib_chiqilmoqda",
                "authorName": "Aziza Karimova",
                "contact": "+998901110011",
                "body": "Haftalik menyuda sabzavotli taomlar kam; o‘quvchilar shikoyat qilmoqda.",
                "action": "",
            },
            {
                "number": "S-02/26",
                "title": "Sport zalidagi jihozlar yaxshi",
                "area": "sport",
                "score": 5,
                "status": "qabul_qilindi",
                "authorName": "Jasur Aliyev",
                "contact": "+998907770022",
                "body": "Yangi to‘plar va matlar o‘rnatilgan — mashg‘ulot sifatli.",
                "action": "Rahmat — sport bo‘limiga yetkazildi.",
            },
            {
                "number": "S-03/26",
                "title": "Hovli tozaligi past",
                "area": "tozalik",
                "score": 1,
                "status": "yangi",
                "authorName": "Nilufar Saidova",
                "contact": "+998933330033",
                "body": "Asosiy chiqish yonida axlat idishi to‘lib ketgan.",
                "action": "",
            },
            {
                "number": "S-04/26",
                "title": "Matematika darsi tushunarli",
                "area": "dars",
                "score": 4,
                "status": "chora_korildi",
                "authorName": "Ota-ona kengashi",
                "contact": "otaona@maktab.uz",
                "body": "7-A sinfda qo‘shimcha mashg‘ulotlar foydali — davom ettiring.",
                "action": "Qo‘shimcha soat juma 15:00 ga qo‘yildi.",
            },
            {
                "number": "S-05/26",
                "title": "Avtobus kechikadi",
                "area": "transport",
                "score": 2,
                "status": "rad_etildi",
                "authorName": "8-B sinf",
                "contact": "8b@maktab.uz",
                "body": "Ertalab 7:40 marshrut 10–15 daqiqa kechikadi.",
                "action": "Yo‘nalish tashqi tashuvchiga tegishli — murojaat ularga yuborildi.",
            },
            {
                "number": "S-06/26",
                "title": "Kutubxona tinch",
                "area": "kutubxona",
                "score": 5,
                "status": "arxiv",
                "authorName": "Nodira",
                "contact": "+998944440044",
                "body": "O‘qish zali tinch va kitoblar tartibli.",
                "action": "Arxiv — ijobiy baho saqlanadi.",
            },
        ]
        for item in samples:
            rid = str(uuid.uuid4())
            now = _now().isoformat()
            self.reviews[rid] = {
                "id": rid,
                "panelId": panel_id,
                "number": item["number"],
                "title": item["title"],
                "area": item["area"],
                "score": item["score"],
                "status": item["status"],
                "authorName": item["authorName"],
                "contact": item["contact"],
                "body": item["body"],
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

    def _sorted_reviews(self, panel_id: str) -> list[dict[str, Any]]:
        rows = [r for r in self.reviews.values() if r["panelId"] == panel_id]
        status_rank = {
            "yangi": 0,
            "korib_chiqilmoqda": 1,
            "qabul_qilindi": 2,
            "chora_korildi": 3,
            "rad_etildi": 4,
            "arxiv": 5,
        }
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                r["score"],
                r["number"].lower(),
            ),
        )
        return rows

    def _enrich_panel(self, panel: dict[str, Any]) -> dict[str, Any]:
        return {
            **panel,
            "statusLabel": "Ochiq" if panel["status"] == "ochiq" else panel["status"],
        }

    def _enrich_review(
        self,
        review: dict[str, Any],
        *,
        public: bool = False,
    ) -> dict[str, Any]:
        area = review.get("area") or "boshqa"
        score = int(review.get("score") or 3)
        status = review.get("status") or "yangi"
        base = {
            **review,
            "areaLabel": AREA_LABELS.get(area, area),
            "scoreLabel": SCORE_LABELS.get(score, str(score)),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isNew": status == "yangi",
            "isInReview": status == "korib_chiqilmoqda",
            "isAccepted": status == "qabul_qilindi",
            "isActed": status == "chora_korildi",
            "isRejected": status == "rad_etildi",
            "isArchived": status == "arxiv",
            "isOpen": status in ("yangi", "korib_chiqilmoqda", "qabul_qilindi"),
            "isLow": score <= 2,
            "isHigh": score >= 4,
            "hasAction": bool((review.get("action") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def add_review_public(
        self,
        code: str,
        title: str,
        area: str = "oshxona",
        score: int | str = 3,
        author_name: str = "",
        contact: str = "",
        body: str = "",
        number: str = "",
    ) -> dict[str, Any]:
        panel = self.panel_by_code(code)
        if not panel:
            raise ValueError("Panel kodi topilmadi")
        if panel["status"] != "ochiq":
            raise ValueError("Panel yopiq")

        existing = self._sorted_reviews(panel["id"])
        clean_number = (
            _norm_number(number) if number.strip() else _next_review_number(existing)
        )
        clean_title = title.strip()
        clean_area = area.strip().lower()
        clean_score = _parse_score(score)
        clean_author = author_name.strip()
        clean_contact = contact.strip()
        clean_body = body.strip()

        if len(clean_title) < 2:
            raise ValueError("Mavzu juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_area not in AREAS:
            raise ValueError(
                "Yo‘nalish: oshxona / tozalik / dars / kutubxona / "
                "sport / transport / medpunkt / boshqa"
            )
        if len(clean_author) < 2:
            raise ValueError("Muallif ismi kerak")
        if len(clean_author) > 80:
            raise ValueError("Muallif ismi 80 belgidan oshmasin")
        if len(clean_contact) < 5:
            raise ValueError("Aloqa (telefon yoki email) kerak")
        if len(clean_contact) > 80:
            raise ValueError("Aloqa 80 belgidan oshmasin")
        if len(clean_body) < 5:
            raise ValueError("Baho matni kamida 5 belgi")
        if len(clean_body) > 800:
            raise ValueError("Baho matni 800 belgidan oshmasin")

        for existing_row in self.reviews.values():
            if (
                existing_row["panelId"] == panel["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu baho raqami allaqachon bor")

        rid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": rid,
            "panelId": panel["id"],
            "number": clean_number,
            "title": clean_title,
            "area": clean_area,
            "score": clean_score,
            "status": "yangi",
            "authorName": clean_author,
            "contact": clean_contact,
            "body": clean_body,
            "action": "",
            "createdAt": now,
            "updatedAt": now,
        }
        self.reviews[rid] = row
        return self._enrich_review(row, public=True)

    def add_review_staff(
        self,
        staff: dict[str, Any],
        panel_id: str,
        title: str,
        area: str = "oshxona",
        score: int | str = 3,
        author_name: str = "",
        contact: str = "",
        body: str = "",
        number: str = "",
        status: str = "yangi",
    ) -> dict[str, Any]:
        panel = self.panels.get(panel_id)
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Panel topilmadi yoki ruxsat yo‘q")

        result = self.add_review_public(
            panel["code"],
            title,
            area,
            score,
            author_name,
            contact,
            body,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / korib_chiqilmoqda / qabul_qilindi / "
                "chora_korildi / rad_etildi / arxiv"
            )
        review = self.reviews[result["id"]]
        review["status"] = clean_status
        review["updatedAt"] = _now().isoformat()
        return self._enrich_review(review)

    def set_review_status(
        self,
        staff: dict[str, Any],
        review_id: str,
        status: str,
        action: str | None = None,
    ) -> dict[str, Any]:
        review = self.reviews.get(review_id)
        if not review:
            raise ValueError("Baho topilmadi")
        panel = self.panels.get(review["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / korib_chiqilmoqda / qabul_qilindi / "
                "chora_korildi / rad_etildi / arxiv"
            )
        review["status"] = clean_status
        if action is not None:
            clean_action = action.strip()
            if len(clean_action) > 600:
                raise ValueError("Chora matni 600 belgidan oshmasin")
            review["action"] = clean_action
        review["updatedAt"] = _now().isoformat()
        return self._enrich_review(review)

    def delete_review(self, staff: dict[str, Any], review_id: str) -> None:
        review = self.reviews.get(review_id)
        if not review:
            raise ValueError("Baho topilmadi")
        panel = self.panels.get(review["panelId"])
        if not panel or panel["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.reviews[review_id]

    def _area_counts(self, reviews: list[dict[str, Any]]) -> dict[str, int]:
        counts = {a: 0 for a in AREAS}
        for review in reviews:
            counts[review["area"]] = counts.get(review["area"], 0) + 1
        return counts

    def _score_counts(self, reviews: list[dict[str, Any]]) -> dict[str, int]:
        counts = {str(s): 0 for s in SCORES}
        for review in reviews:
            key = str(review["score"])
            counts[key] = counts.get(key, 0) + 1
        return counts

    def _status_counts(self, reviews: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for review in reviews:
            counts[review["status"]] = counts.get(review["status"], 0) + 1
        return counts

    def _average_score(self, reviews: list[dict[str, Any]]) -> float:
        if not reviews:
            return 0.0
        total = sum(int(r["score"]) for r in reviews)
        return round(total / len(reviews), 2)

    def _counts(self, reviews: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "reviewsCount": len(reviews),
            "newCount": sum(1 for r in reviews if r["status"] == "yangi"),
            "inReviewCount": sum(
                1 for r in reviews if r["status"] == "korib_chiqilmoqda"
            ),
            "acceptedCount": sum(
                1 for r in reviews if r["status"] == "qabul_qilindi"
            ),
            "actedCount": sum(1 for r in reviews if r["status"] == "chora_korildi"),
            "rejectedCount": sum(1 for r in reviews if r["status"] == "rad_etildi"),
            "archivedCount": sum(1 for r in reviews if r["status"] == "arxiv"),
            "lowCount": sum(1 for r in reviews if int(r["score"]) <= 2),
            "highCount": sum(1 for r in reviews if int(r["score"]) >= 4),
            "averageScore": self._average_score(reviews),
        }

    def public_panel_view(self, code: str) -> dict[str, Any] | None:
        panel = self.panel_by_code(code)
        if not panel:
            return None
        person = self.staff.get(panel.get("staffId", ""), {})
        raw = [
            r
            for r in self._sorted_reviews(panel["id"])
            if r["status"] != "arxiv"
        ]
        reviews = [self._enrich_review(r, public=True) for r in raw]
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
            "reviews": reviews,
            **self._counts(reviews),
            "areas": AREAS,
            "areaLabels": AREA_LABELS,
            "scores": SCORES,
            "scoreLabels": {str(k): v for k, v in SCORE_LABELS.items()},
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "areaCounts": self._area_counts(reviews),
            "scoreCounts": self._score_counts(reviews),
            "statusCounts": self._status_counts(reviews),
        }

    def staff_panels(self, staff: dict[str, Any]) -> dict[str, Any]:
        panels = self.panels_for_staff(staff["id"])
        payload = []
        for panel in panels:
            reviews = [
                self._enrich_review(r) for r in self._sorted_reviews(panel["id"])
            ]
            enriched = self._enrich_panel(panel)
            payload.append(
                {
                    **enriched,
                    "reviews": reviews,
                    **self._counts(reviews),
                    "areaCounts": self._area_counts(reviews),
                    "scoreCounts": self._score_counts(reviews),
                    "statusCounts": self._status_counts(reviews),
                }
            )
        return {
            "staff": staff,
            "panels": payload,
            "areas": AREAS,
            "areaLabels": AREA_LABELS,
            "scores": SCORES,
            "scoreLabels": {str(k): v for k, v in SCORE_LABELS.items()},
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
