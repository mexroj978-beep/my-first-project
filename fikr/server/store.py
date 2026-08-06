"""In-memory store for FIKR — ota-ona fikr paneli (NPS)."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


THEMES = [
    "dars",
    "muloqot",
    "xavfsizlik",
    "ovqat",
    "sport",
    "tartib",
    "tolov",
    "boshqa",
]

THEME_LABELS = {
    "dars": "Dars sifati",
    "muloqot": "Muloqot",
    "xavfsizlik": "Xavfsizlik",
    "ovqat": "Ovqatlanish",
    "sport": "Sport / to‘garak",
    "tartib": "Tartib-intizom",
    "tolov": "To‘lovlar",
    "boshqa": "Boshqa",
}

STATUSES = [
    "yangi",
    "korib_chiqilmoqda",
    "javob_berildi",
    "yopildi",
    "rad_etildi",
    "arxiv",
]

STATUS_LABELS = {
    "yangi": "Yangi",
    "korib_chiqilmoqda": "Ko‘rib chiqilmoqda",
    "javob_berildi": "Javob berildi",
    "yopildi": "Yopildi",
    "rad_etildi": "Rad etildi",
    "arxiv": "Arxiv",
}

SEGMENTS = ["tanqidchi", "neytral", "tarafdor"]

SEGMENT_LABELS = {
    "tanqidchi": "Tanqidchi",
    "neytral": "Neytral",
    "tarafdor": "Tarafdor",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _norm_number(value: str) -> str:
    clean = (value or "").strip()
    if len(clean) < 1:
        raise ValueError("Fikr raqami kerak")
    if len(clean) > 40:
        raise ValueError("Fikr raqami 40 belgidan oshmasin")
    return clean


def _next_feedback_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"F-{seq:02d}/26"


def _parse_nps(score: int | str) -> int:
    try:
        value = int(score)
    except (TypeError, ValueError) as exc:
        raise ValueError("NPS ball 0 dan 10 gacha butun son") from exc
    if value < 0 or value > 10:
        raise ValueError("NPS ball 0 dan 10 gacha")
    return value


def nps_segment(score: int) -> str:
    if score <= 6:
        return "tanqidchi"
    if score <= 8:
        return "neytral"
    return "tarafdor"


class Store:
    def __init__(self) -> None:
        self.coordinators: dict[str, dict[str, Any]] = {}
        self.boards: dict[str, dict[str, Any]] = {}
        self.feedbacks: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> coordinator_id
        self._seed()

    def _seed(self) -> None:
        cid = str(uuid.uuid4())
        self.coordinators[cid] = {
            "id": cid,
            "name": "Nilufar Yusupova",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        board_id = str(uuid.uuid4())
        self.boards[board_id] = {
            "id": board_id,
            "name": "1-son maktab ota-ona fikri",
            "school": "1-son maktab",
            "code": "7AFIKR",
            "term": "2025–2026",
            "status": "ochiq",
            "coordinatorId": cid,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "F-01/26",
                "title": "Darsda uy vazifasi haddan ortiq",
                "theme": "dars",
                "nps": 4,
                "status": "korib_chiqilmoqda",
                "authorName": "Ota — Aziza",
                "contact": "+998901110011",
                "body": "7-sinfda har kuni 3–4 soatlik uy vazifa — bolalar charchayapti.",
                "reply": "",
            },
            {
                "number": "F-02/26",
                "title": "Direktor ota-onalar bilan ochiq suhbat qildi",
                "theme": "muloqot",
                "nps": 10,
                "status": "javob_berildi",
                "authorName": "Ona — Madina",
                "contact": "+998907770022",
                "body": "Mart oyidagi uchrashuv juda foydali bo‘ldi — savollarga aniq javob oldik.",
                "reply": "Rahmat! Keyingi ochiq suhbat 15-aprelda.",
            },
            {
                "number": "F-03/26",
                "title": "Maktab hovlisi yoritilishi past",
                "theme": "xavfsizlik",
                "nps": 5,
                "status": "yangi",
                "authorName": "Ota — Sardor",
                "contact": "+998933330033",
                "body": "Qishda soat 17:00 dan keyin hovli qorong‘i — farzandlarini kutayotgan ota-onalar bezovta.",
                "reply": "",
            },
            {
                "number": "F-04/26",
                "title": "Oshxona menyusi yaxshilandi",
                "theme": "ovqat",
                "nps": 9,
                "status": "yopildi",
                "authorName": "Ona — Dilnoza",
                "contact": "dilnoza@mail.uz",
                "body": "Meva va salatlar qo‘shilgani uchun minnatdormiz.",
                "reply": "Fikr uchun rahmat — menyu har chorak yangilanadi.",
            },
            {
                "number": "F-05/26",
                "title": "Sport to‘garagi jadvali noaniq",
                "theme": "sport",
                "nps": 7,
                "status": "rad_etildi",
                "authorName": "Ota — Jasur",
                "contact": "jasur@maktab.uz",
                "body": "Futbol to‘garagi qaysi kun ekani Telegramda chalkash.",
                "reply": "Jadval allaqachon e’lon qilingan — qayta yuborildi.",
            },
            {
                "number": "F-06/26",
                "title": "Obuna to‘lovi eslatmasi kech keldi",
                "theme": "tolov",
                "nps": 6,
                "status": "arxiv",
                "authorName": "Ona — Sevara",
                "contact": "+998944440044",
                "body": "To‘lov muddati o‘tgach eslatma keldi — oldinroq ogohlantirish kerak.",
                "reply": "Arxiv — eslatma tizimi yangilandi.",
            },
        ]
        for item in samples:
            fid = str(uuid.uuid4())
            now = _now().isoformat()
            score = item["nps"]
            self.feedbacks[fid] = {
                "id": fid,
                "boardId": board_id,
                "number": item["number"],
                "title": item["title"],
                "theme": item["theme"],
                "nps": score,
                "segment": nps_segment(score),
                "status": item["status"],
                "authorName": item["authorName"],
                "contact": item["contact"],
                "body": item["body"],
                "reply": item["reply"],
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

    def _sorted_feedbacks(self, board_id: str) -> list[dict[str, Any]]:
        rows = [f for f in self.feedbacks.values() if f["boardId"] == board_id]
        status_rank = {
            "yangi": 0,
            "korib_chiqilmoqda": 1,
            "javob_berildi": 2,
            "yopildi": 3,
            "rad_etildi": 4,
            "arxiv": 5,
        }
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                r["nps"],
                r["number"].lower(),
            ),
        )
        return rows

    def _enrich_board(self, board: dict[str, Any]) -> dict[str, Any]:
        return {
            **board,
            "statusLabel": "Ochiq" if board["status"] == "ochiq" else board["status"],
        }

    def _enrich_feedback(
        self,
        feedback: dict[str, Any],
        *,
        public: bool = False,
    ) -> dict[str, Any]:
        theme = feedback.get("theme") or "boshqa"
        status = feedback.get("status") or "yangi"
        score = int(feedback.get("nps", 0))
        segment = feedback.get("segment") or nps_segment(score)
        base = {
            **feedback,
            "themeLabel": THEME_LABELS.get(theme, theme),
            "segmentLabel": SEGMENT_LABELS.get(segment, segment),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isNew": status == "yangi",
            "isInReview": status == "korib_chiqilmoqda",
            "isReplied": status == "javob_berildi",
            "isClosed": status == "yopildi",
            "isRejected": status == "rad_etildi",
            "isArchived": status == "arxiv",
            "isOpen": status in ("yangi", "korib_chiqilmoqda"),
            "isDetractor": segment == "tanqidchi",
            "isPassive": segment == "neytral",
            "isPromoter": segment == "tarafdor",
            "hasReply": bool((feedback.get("reply") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def add_feedback_public(
        self,
        code: str,
        title: str,
        theme: str = "dars",
        nps: int | str = 7,
        author_name: str = "",
        contact: str = "",
        body: str = "",
        number: str = "",
    ) -> dict[str, Any]:
        board = self.board_by_code(code)
        if not board:
            raise ValueError("Panel kodi topilmadi")
        if board["status"] != "ochiq":
            raise ValueError("Panel yopiq")

        existing = self._sorted_feedbacks(board["id"])
        clean_number = (
            _norm_number(number) if number.strip() else _next_feedback_number(existing)
        )
        clean_title = title.strip()
        clean_theme = theme.strip().lower()
        clean_nps = _parse_nps(nps)
        clean_author = author_name.strip()
        clean_contact = contact.strip()
        clean_body = body.strip()

        if len(clean_title) < 2:
            raise ValueError("Mavzu juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_theme not in THEMES:
            raise ValueError(
                "Mavzu: dars / muloqot / xavfsizlik / ovqat / sport / "
                "tartib / tolov / boshqa"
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
            raise ValueError("Fikr matni kamida 5 belgi")
        if len(clean_body) > 800:
            raise ValueError("Fikr matni 800 belgidan oshmasin")

        for existing_row in self.feedbacks.values():
            if (
                existing_row["boardId"] == board["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu fikr raqami allaqachon bor")

        fid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": fid,
            "boardId": board["id"],
            "number": clean_number,
            "title": clean_title,
            "theme": clean_theme,
            "nps": clean_nps,
            "segment": nps_segment(clean_nps),
            "status": "yangi",
            "authorName": clean_author,
            "contact": clean_contact,
            "body": clean_body,
            "reply": "",
            "createdAt": now,
            "updatedAt": now,
        }
        self.feedbacks[fid] = row
        return self._enrich_feedback(row, public=True)

    def add_feedback_coordinator(
        self,
        coordinator: dict[str, Any],
        board_id: str,
        title: str,
        theme: str = "dars",
        nps: int | str = 7,
        author_name: str = "",
        contact: str = "",
        body: str = "",
        number: str = "",
        status: str = "yangi",
    ) -> dict[str, Any]:
        board = self.boards.get(board_id)
        if not board or board["coordinatorId"] != coordinator["id"]:
            raise ValueError("Panel topilmadi yoki ruxsat yo‘q")

        result = self.add_feedback_public(
            board["code"],
            title,
            theme,
            nps,
            author_name,
            contact,
            body,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / korib_chiqilmoqda / javob_berildi / "
                "yopildi / rad_etildi / arxiv"
            )
        feedback = self.feedbacks[result["id"]]
        feedback["status"] = clean_status
        feedback["updatedAt"] = _now().isoformat()
        return self._enrich_feedback(feedback)

    def set_feedback_status(
        self,
        coordinator: dict[str, Any],
        feedback_id: str,
        status: str,
        reply: str | None = None,
    ) -> dict[str, Any]:
        feedback = self.feedbacks.get(feedback_id)
        if not feedback:
            raise ValueError("Fikr topilmadi")
        board = self.boards.get(feedback["boardId"])
        if not board or board["coordinatorId"] != coordinator["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / korib_chiqilmoqda / javob_berildi / "
                "yopildi / rad_etildi / arxiv"
            )
        feedback["status"] = clean_status
        if reply is not None:
            clean_reply = reply.strip()
            if len(clean_reply) > 600:
                raise ValueError("Javob matni 600 belgidan oshmasin")
            feedback["reply"] = clean_reply
        feedback["updatedAt"] = _now().isoformat()
        return self._enrich_feedback(feedback)

    def delete_feedback(self, coordinator: dict[str, Any], feedback_id: str) -> None:
        feedback = self.feedbacks.get(feedback_id)
        if not feedback:
            raise ValueError("Fikr topilmadi")
        board = self.boards.get(feedback["boardId"])
        if not board or board["coordinatorId"] != coordinator["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.feedbacks[feedback_id]

    def _theme_counts(self, feedbacks: list[dict[str, Any]]) -> dict[str, int]:
        counts = {t: 0 for t in THEMES}
        for item in feedbacks:
            counts[item["theme"]] = counts.get(item["theme"], 0) + 1
        return counts

    def _segment_counts(self, feedbacks: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in SEGMENTS}
        for item in feedbacks:
            seg = item.get("segment") or nps_segment(int(item["nps"]))
            counts[seg] = counts.get(seg, 0) + 1
        return counts

    def _status_counts(self, feedbacks: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for item in feedbacks:
            counts[item["status"]] = counts.get(item["status"], 0) + 1
        return counts

    def _nps_index(self, feedbacks: list[dict[str, Any]]) -> float | None:
        if not feedbacks:
            return None
        total = len(feedbacks)
        promoters = sum(
            1
            for f in feedbacks
            if (f.get("segment") or nps_segment(int(f["nps"]))) == "tarafdor"
        )
        detractors = sum(
            1
            for f in feedbacks
            if (f.get("segment") or nps_segment(int(f["nps"]))) == "tanqidchi"
        )
        return round((promoters - detractors) / total * 100, 1)

    def _average_nps(self, feedbacks: list[dict[str, Any]]) -> float | None:
        if not feedbacks:
            return None
        return round(sum(int(f["nps"]) for f in feedbacks) / len(feedbacks), 2)

    def _counts(self, feedbacks: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "feedbacksCount": len(feedbacks),
            "newCount": sum(1 for f in feedbacks if f["status"] == "yangi"),
            "inReviewCount": sum(
                1 for f in feedbacks if f["status"] == "korib_chiqilmoqda"
            ),
            "repliedCount": sum(
                1 for f in feedbacks if f["status"] == "javob_berildi"
            ),
            "closedCount": sum(1 for f in feedbacks if f["status"] == "yopildi"),
            "rejectedCount": sum(1 for f in feedbacks if f["status"] == "rad_etildi"),
            "archivedCount": sum(1 for f in feedbacks if f["status"] == "arxiv"),
            "detractorCount": sum(
                1
                for f in feedbacks
                if (f.get("segment") or nps_segment(int(f["nps"]))) == "tanqidchi"
            ),
            "passiveCount": sum(
                1
                for f in feedbacks
                if (f.get("segment") or nps_segment(int(f["nps"]))) == "neytral"
            ),
            "promoterCount": sum(
                1
                for f in feedbacks
                if (f.get("segment") or nps_segment(int(f["nps"]))) == "tarafdor"
            ),
            "openCount": sum(
                1 for f in feedbacks if f["status"] in ("yangi", "korib_chiqilmoqda")
            ),
            "npsIndex": self._nps_index(feedbacks),
            "averageNps": self._average_nps(feedbacks),
        }

    def public_board_view(self, code: str) -> dict[str, Any] | None:
        board = self.board_by_code(code)
        if not board:
            return None
        person = self.coordinators.get(board.get("coordinatorId", ""), {})
        raw = [
            f
            for f in self._sorted_feedbacks(board["id"])
            if f["status"] != "arxiv"
        ]
        feedbacks = [self._enrich_feedback(f, public=True) for f in raw]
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
            "feedbacks": feedbacks,
            **self._counts(feedbacks),
            "themes": THEMES,
            "themeLabels": THEME_LABELS,
            "segments": SEGMENTS,
            "segmentLabels": SEGMENT_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "themeCounts": self._theme_counts(feedbacks),
            "segmentCounts": self._segment_counts(feedbacks),
            "statusCounts": self._status_counts(feedbacks),
        }

    def coordinator_boards(self, coordinator: dict[str, Any]) -> dict[str, Any]:
        boards = self.boards_for_coordinator(coordinator["id"])
        payload = []
        for board in boards:
            feedbacks = [
                self._enrich_feedback(f) for f in self._sorted_feedbacks(board["id"])
            ]
            enriched = self._enrich_board(board)
            payload.append(
                {
                    **enriched,
                    "feedbacks": feedbacks,
                    **self._counts(feedbacks),
                    "themeCounts": self._theme_counts(feedbacks),
                    "segmentCounts": self._segment_counts(feedbacks),
                    "statusCounts": self._status_counts(feedbacks),
                }
            )
        return {
            "coordinator": coordinator,
            "boards": payload,
            "themes": THEMES,
            "themeLabels": THEME_LABELS,
            "segments": SEGMENTS,
            "segmentLabels": SEGMENT_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
