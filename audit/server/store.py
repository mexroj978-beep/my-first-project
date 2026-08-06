"""In-memory store for AUDIT — maktab ichki auditi."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


DOMAINS = [
    "moliyaviy",
    "xavfsizlik",
    "hujjat",
    "pedagogik",
    "infratuzilma",
    "kadr",
    "boshqa",
]

DOMAIN_LABELS = {
    "moliyaviy": "Moliyaviy",
    "xavfsizlik": "Xavfsizlik",
    "hujjat": "Hujjatlar",
    "pedagogik": "Pedagogik",
    "infratuzilma": "Infratuzilma",
    "kadr": "Kadrlar",
    "boshqa": "Boshqa",
}

SEVERITIES = ["past", "oddiy", "yuqori", "kritik"]

SEVERITY_LABELS = {
    "past": "Past",
    "oddiy": "Oddiy",
    "yuqori": "Yuqori",
    "kritik": "Kritik",
}

SEVERITY_RANK = {
    "past": 0,
    "oddiy": 1,
    "yuqori": 2,
    "kritik": 3,
}

STATUSES = [
    "yangi",
    "tekshirilmoqda",
    "tasdiqlandi",
    "bartaraf",
    "rad_etildi",
    "arxiv",
]

STATUS_LABELS = {
    "yangi": "Yangi",
    "tekshirilmoqda": "Tekshirilmoqda",
    "tasdiqlandi": "Tasdiqlandi",
    "bartaraf": "Bartaraf etildi",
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
        raise ValueError("Topilma raqami kerak")
    if len(clean) > 40:
        raise ValueError("Topilma raqami 40 belgidan oshmasin")
    return clean


def _next_finding_number(entries: list[dict[str, Any]]) -> str:
    seq = len(entries) + 1
    return f"A-{seq:02d}/26"


def _parse_severity(severity: str) -> str:
    clean = (severity or "").strip().lower()
    if clean not in SEVERITIES:
        raise ValueError("Og‘irlik: past / oddiy / yuqori / kritik")
    return clean


class Store:
    def __init__(self) -> None:
        self.auditors: dict[str, dict[str, Any]] = {}
        self.boards: dict[str, dict[str, Any]] = {}
        self.findings: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> auditor_id
        self._seed()

    def _seed(self) -> None:
        auditor_id = str(uuid.uuid4())
        self.auditors[auditor_id] = {
            "id": auditor_id,
            "name": "Dilshod Karimov",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        board_id = str(uuid.uuid4())
        self.boards[board_id] = {
            "id": board_id,
            "name": "1-son maktab ichki auditi",
            "school": "1-son maktab",
            "code": "7AUDIT",
            "term": "2025–2026",
            "status": "ochiq",
            "auditorId": auditor_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "number": "A-01/26",
                "title": "Kassa kitobi kechikib to‘ldirilgan",
                "domain": "moliyaviy",
                "severity": "yuqori",
                "status": "tekshirilmoqda",
                "authorName": "Ichki auditor",
                "contact": "+998901110011",
                "body": "Yanvar–fevral oyida 4 ta kunlik yozuv 2 kun kechikib kiritilgan.",
                "remedy": "",
            },
            {
                "number": "A-02/26",
                "title": "Yong‘in o‘chirish vositalari muddati o‘tgan",
                "domain": "xavfsizlik",
                "severity": "kritik",
                "status": "tasdiqlandi",
                "authorName": "Xavfsizlik bo‘limi",
                "contact": "+998907770022",
                "body": "2-qavat yo‘lakdagi 3 ta o‘chirgich muddati 2025-yilda tugagan.",
                "remedy": "Yangi o‘chirgichlar buyurtma qilindi — yetkazish 10 kun ichida.",
            },
            {
                "number": "A-03/26",
                "title": "O‘quvchilar shaxsiy ish papkalari to‘liq emas",
                "domain": "hujjat",
                "severity": "oddiy",
                "status": "yangi",
                "authorName": "Arxiv nazorati",
                "contact": "+998933330033",
                "body": "7-A sinfda 5 ta o‘quvchida tibbiy ma’lumotnoma nusxasi yo‘q.",
                "remedy": "",
            },
            {
                "number": "A-04/26",
                "title": "Dars jadvali o‘zgartirishlari jurnalda yo‘q",
                "domain": "pedagogik",
                "severity": "oddiy",
                "status": "bartaraf",
                "authorName": "O‘quv bo‘limi",
                "contact": "oqish@maktab.uz",
                "body": "Fevral oyidagi 3 ta almashtirish elektron jurnalda qayd etilmagan.",
                "remedy": "Jurnal yangilandi; tartib qayta eslatildi.",
            },
            {
                "number": "A-05/26",
                "title": "Sport zalidagi shift yorilgan",
                "domain": "infratuzilma",
                "severity": "yuqori",
                "status": "rad_etildi",
                "authorName": "Xo‘jalik",
                "contact": "xojalik@maktab.uz",
                "body": "Zal markazida shift bo‘ylab 40 sm yoriq kuzatildi.",
                "remedy": "Tashqi ekspertiza kerak — joriy byudjetda mablag‘ yo‘q.",
            },
            {
                "number": "A-06/26",
                "title": "Yangi o‘qituvchi shartnomasi arxivda",
                "domain": "kadr",
                "severity": "past",
                "status": "arxiv",
                "authorName": "Kadrlar",
                "contact": "+998944440044",
                "body": "Mart oyidagi qabul shartnomasi papkaga joylashtirilgan.",
                "remedy": "Arxiv — tekshiruv yopildi.",
            },
        ]
        for item in samples:
            fid = str(uuid.uuid4())
            now = _now().isoformat()
            self.findings[fid] = {
                "id": fid,
                "boardId": board_id,
                "number": item["number"],
                "title": item["title"],
                "domain": item["domain"],
                "severity": item["severity"],
                "status": item["status"],
                "authorName": item["authorName"],
                "contact": item["contact"],
                "body": item["body"],
                "remedy": item["remedy"],
                "createdAt": now,
                "updatedAt": now,
            }

    def register_auditor(self, name: str, phone: str) -> dict[str, Any]:
        clean_name = name.strip()
        clean_phone = phone.strip()
        if len(clean_name) < 2:
            raise ValueError("Ism juda qisqa")
        aid = str(uuid.uuid4())
        self.auditors[aid] = {
            "id": aid,
            "name": clean_name,
            "phone": clean_phone,
            "createdAt": _now().isoformat(),
        }
        token = secrets.token_urlsafe(24)
        self.tokens[token] = aid
        return {"token": token, "auditor": self.auditors[aid]}

    def auditor_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        aid = self.tokens.get(token)
        if not aid:
            return None
        return self.auditors.get(aid)

    def create_board(
        self,
        auditor: dict[str, Any],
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
            "auditorId": auditor["id"],
            "createdAt": _now().isoformat(),
        }
        self.boards[bid] = row
        return self._enrich_board(row)

    def boards_for_auditor(self, auditor_id: str) -> list[dict[str, Any]]:
        return [b for b in self.boards.values() if b["auditorId"] == auditor_id]

    def board_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.boards.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_findings(self, board_id: str) -> list[dict[str, Any]]:
        rows = [f for f in self.findings.values() if f["boardId"] == board_id]
        status_rank = {
            "yangi": 0,
            "tekshirilmoqda": 1,
            "tasdiqlandi": 2,
            "bartaraf": 3,
            "rad_etildi": 4,
            "arxiv": 5,
        }
        rows.sort(
            key=lambda r: (
                status_rank.get(r["status"], 9),
                -SEVERITY_RANK.get(r["severity"], 0),
                r["number"].lower(),
            ),
        )
        return rows

    def _enrich_board(self, board: dict[str, Any]) -> dict[str, Any]:
        return {
            **board,
            "statusLabel": "Ochiq" if board["status"] == "ochiq" else board["status"],
        }

    def _enrich_finding(
        self,
        finding: dict[str, Any],
        *,
        public: bool = False,
    ) -> dict[str, Any]:
        domain = finding.get("domain") or "boshqa"
        severity = finding.get("severity") or "oddiy"
        status = finding.get("status") or "yangi"
        base = {
            **finding,
            "domainLabel": DOMAIN_LABELS.get(domain, domain),
            "severityLabel": SEVERITY_LABELS.get(severity, severity),
            "statusLabel": STATUS_LABELS.get(status, status),
            "isNew": status == "yangi",
            "isInReview": status == "tekshirilmoqda",
            "isConfirmed": status == "tasdiqlandi",
            "isResolved": status == "bartaraf",
            "isRejected": status == "rad_etildi",
            "isArchived": status == "arxiv",
            "isOpen": status in ("yangi", "tekshirilmoqda", "tasdiqlandi"),
            "isCritical": severity == "kritik",
            "isHigh": severity in ("yuqori", "kritik"),
            "hasRemedy": bool((finding.get("remedy") or "").strip()),
        }
        if public:
            base.pop("contact", None)
        return base

    def add_finding_public(
        self,
        code: str,
        title: str,
        domain: str = "hujjat",
        severity: str = "oddiy",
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

        existing = self._sorted_findings(board["id"])
        clean_number = (
            _norm_number(number) if number.strip() else _next_finding_number(existing)
        )
        clean_title = title.strip()
        clean_domain = domain.strip().lower()
        clean_severity = _parse_severity(severity)
        clean_author = author_name.strip()
        clean_contact = contact.strip()
        clean_body = body.strip()

        if len(clean_title) < 2:
            raise ValueError("Mavzu juda qisqa")
        if len(clean_title) > 120:
            raise ValueError("Mavzu 120 belgidan oshmasin")
        if clean_domain not in DOMAINS:
            raise ValueError(
                "Domen: moliyaviy / xavfsizlik / hujjat / pedagogik / "
                "infratuzilma / kadr / boshqa"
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
            raise ValueError("Topilma matni kamida 5 belgi")
        if len(clean_body) > 800:
            raise ValueError("Topilma matni 800 belgidan oshmasin")

        for existing_row in self.findings.values():
            if (
                existing_row["boardId"] == board["id"]
                and existing_row["number"].lower() == clean_number.lower()
            ):
                raise ValueError("Shu topilma raqami allaqachon bor")

        fid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": fid,
            "boardId": board["id"],
            "number": clean_number,
            "title": clean_title,
            "domain": clean_domain,
            "severity": clean_severity,
            "status": "yangi",
            "authorName": clean_author,
            "contact": clean_contact,
            "body": clean_body,
            "remedy": "",
            "createdAt": now,
            "updatedAt": now,
        }
        self.findings[fid] = row
        return self._enrich_finding(row, public=True)

    def add_finding_auditor(
        self,
        auditor: dict[str, Any],
        board_id: str,
        title: str,
        domain: str = "hujjat",
        severity: str = "oddiy",
        author_name: str = "",
        contact: str = "",
        body: str = "",
        number: str = "",
        status: str = "yangi",
    ) -> dict[str, Any]:
        board = self.boards.get(board_id)
        if not board or board["auditorId"] != auditor["id"]:
            raise ValueError("Panel topilmadi yoki ruxsat yo‘q")

        result = self.add_finding_public(
            board["code"],
            title,
            domain,
            severity,
            author_name,
            contact,
            body,
            number,
        )
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / tekshirilmoqda / tasdiqlandi / "
                "bartaraf / rad_etildi / arxiv"
            )
        finding = self.findings[result["id"]]
        finding["status"] = clean_status
        finding["updatedAt"] = _now().isoformat()
        return self._enrich_finding(finding)

    def set_finding_status(
        self,
        auditor: dict[str, Any],
        finding_id: str,
        status: str,
        remedy: str | None = None,
    ) -> dict[str, Any]:
        finding = self.findings.get(finding_id)
        if not finding:
            raise ValueError("Topilma topilmadi")
        board = self.boards.get(finding["boardId"])
        if not board or board["auditorId"] != auditor["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: yangi / tekshirilmoqda / tasdiqlandi / "
                "bartaraf / rad_etildi / arxiv"
            )
        finding["status"] = clean_status
        if remedy is not None:
            clean_remedy = remedy.strip()
            if len(clean_remedy) > 600:
                raise ValueError("Chora matni 600 belgidan oshmasin")
            finding["remedy"] = clean_remedy
        finding["updatedAt"] = _now().isoformat()
        return self._enrich_finding(finding)

    def delete_finding(self, auditor: dict[str, Any], finding_id: str) -> None:
        finding = self.findings.get(finding_id)
        if not finding:
            raise ValueError("Topilma topilmadi")
        board = self.boards.get(finding["boardId"])
        if not board or board["auditorId"] != auditor["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.findings[finding_id]

    def _domain_counts(self, findings: list[dict[str, Any]]) -> dict[str, int]:
        counts = {d: 0 for d in DOMAINS}
        for finding in findings:
            counts[finding["domain"]] = counts.get(finding["domain"], 0) + 1
        return counts

    def _severity_counts(self, findings: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in SEVERITIES}
        for finding in findings:
            counts[finding["severity"]] = counts.get(finding["severity"], 0) + 1
        return counts

    def _status_counts(self, findings: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for finding in findings:
            counts[finding["status"]] = counts.get(finding["status"], 0) + 1
        return counts

    def _counts(self, findings: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "findingsCount": len(findings),
            "newCount": sum(1 for f in findings if f["status"] == "yangi"),
            "inReviewCount": sum(
                1 for f in findings if f["status"] == "tekshirilmoqda"
            ),
            "confirmedCount": sum(
                1 for f in findings if f["status"] == "tasdiqlandi"
            ),
            "resolvedCount": sum(1 for f in findings if f["status"] == "bartaraf"),
            "rejectedCount": sum(1 for f in findings if f["status"] == "rad_etildi"),
            "archivedCount": sum(1 for f in findings if f["status"] == "arxiv"),
            "criticalCount": sum(1 for f in findings if f["severity"] == "kritik"),
            "highCount": sum(
                1 for f in findings if f["severity"] in ("yuqori", "kritik")
            ),
            "openCount": sum(
                1
                for f in findings
                if f["status"] in ("yangi", "tekshirilmoqda", "tasdiqlandi")
            ),
        }

    def public_board_view(self, code: str) -> dict[str, Any] | None:
        board = self.board_by_code(code)
        if not board:
            return None
        person = self.auditors.get(board.get("auditorId", ""), {})
        raw = [
            f
            for f in self._sorted_findings(board["id"])
            if f["status"] != "arxiv"
        ]
        findings = [self._enrich_finding(f, public=True) for f in raw]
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
                "auditorName": person.get("name", ""),
            },
            "findings": findings,
            **self._counts(findings),
            "domains": DOMAINS,
            "domainLabels": DOMAIN_LABELS,
            "severities": SEVERITIES,
            "severityLabels": SEVERITY_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
            "domainCounts": self._domain_counts(findings),
            "severityCounts": self._severity_counts(findings),
            "statusCounts": self._status_counts(findings),
        }

    def auditor_boards(self, auditor: dict[str, Any]) -> dict[str, Any]:
        boards = self.boards_for_auditor(auditor["id"])
        payload = []
        for board in boards:
            findings = [
                self._enrich_finding(f) for f in self._sorted_findings(board["id"])
            ]
            enriched = self._enrich_board(board)
            payload.append(
                {
                    **enriched,
                    "findings": findings,
                    **self._counts(findings),
                    "domainCounts": self._domain_counts(findings),
                    "severityCounts": self._severity_counts(findings),
                    "statusCounts": self._status_counts(findings),
                }
            )
        return {
            "auditor": auditor,
            "boards": payload,
            "domains": DOMAINS,
            "domainLabels": DOMAIN_LABELS,
            "severities": SEVERITIES,
            "severityLabels": SEVERITY_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
