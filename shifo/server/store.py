"""In-memory store for SHIFO — maktab tibbiy punkti."""

from __future__ import annotations

import secrets
import uuid
from datetime import date, datetime, timezone
from typing import Any


KINDS = ["isitma", "boshi_ogriq", "jarohat", "allergiya", "dori", "boshqa"]

KIND_LABELS = {
    "isitma": "Isitma",
    "boshi_ogriq": "Bosh og‘rig‘i",
    "jarohat": "Jarohat",
    "allergiya": "Allergiya",
    "dori": "Dori berish",
    "boshqa": "Boshqa",
}

SEVERITIES = ["yengil", "ortacha", "shoshilinch"]

SEVERITY_LABELS = {
    "yengil": "Yengil",
    "ortacha": "O‘rtacha",
    "shoshilinch": "Shoshilinch",
}

URGENT_SEVERITIES = {"shoshilinch"}
MILD_SEVERITIES = {"yengil"}

STATUSES = ["qabulda", "davolanmoqda", "ota_xabardor", "uyga_yuborildi", "yopildi"]

STATUS_LABELS = {
    "qabulda": "Qabulda",
    "davolanmoqda": "Davolanmoqda",
    "ota_xabardor": "Ota-ona xabardor",
    "uyga_yuborildi": "Uyga yuborildi",
    "yopildi": "Yopildi",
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


def _norm_time(value: str) -> str:
    clean = (value or "").strip()
    if not clean:
        return ""
    parts = clean.split(":")
    if len(parts) != 2:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
    try:
        hour = int(parts[0])
        minute = int(parts[1])
    except ValueError as exc:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin") from exc
    if hour < 0 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Vaqt HH:MM formatida bo‘lsin")
    return f"{hour:02d}:{minute:02d}"


class Store:
    def __init__(self) -> None:
        self.staff: dict[str, dict[str, Any]] = {}
        self.offices: dict[str, dict[str, Any]] = {}
        self.visits: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> staff_id
        self._seed()

    def _seed(self) -> None:
        staff_id = str(uuid.uuid4())
        self.staff[staff_id] = {
            "id": staff_id,
            "name": "Nilufar Abdullayeva",
            "phone": "+998901234567",
            "createdAt": _now().isoformat(),
        }
        office_id = str(uuid.uuid4())
        self.offices[office_id] = {
            "id": office_id,
            "name": "1-son maktab tibbiy punkti",
            "school": "1-son maktab",
            "code": "7ASHFO",
            "term": "2025–2026",
            "status": "ochiq",
            "staffId": staff_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "studentName": "Aziza Karimova",
                "className": "7-A",
                "visitDate": "2026-08-02",
                "visitTime": "09:20",
                "kind": "isitma",
                "severity": "ortacha",
                "status": "davolanmoqda",
                "detail": "Harorat 38.1 — dam oldirish",
                "treatment": "Paratsetamol",
            },
            {
                "studentName": "Jasur Aliyev",
                "className": "8-B",
                "visitDate": "2026-08-02",
                "visitTime": "10:05",
                "kind": "jarohat",
                "severity": "yengil",
                "status": "qabulda",
                "detail": "Tizzada mayda tirnalish",
                "treatment": "Antiseptik",
            },
            {
                "studentName": "Madina Yusupova",
                "className": "9-A",
                "visitDate": "2026-08-01",
                "visitTime": "11:40",
                "kind": "allergiya",
                "severity": "shoshilinch",
                "status": "ota_xabardor",
                "detail": "Chang allergiyasi — qichishish",
                "treatment": "Antigistamin",
            },
            {
                "studentName": "Sardor Toshmatov",
                "className": "6-V",
                "visitDate": "2026-07-31",
                "visitTime": "13:15",
                "kind": "boshi_ogriq",
                "severity": "yengil",
                "status": "uyga_yuborildi",
                "detail": "Darsdan keyin charchoq",
                "treatment": "Dam olish",
            },
            {
                "studentName": "Dilshod Rahimov",
                "className": "10-A",
                "visitDate": "2026-07-30",
                "visitTime": "14:00",
                "kind": "dori",
                "severity": "yengil",
                "status": "yopildi",
                "detail": "Ota-ona ruxsati bilan dori berildi",
                "treatment": "Doktor retsepti",
            },
        ]
        for sample in samples:
            vid = str(uuid.uuid4())
            created = _now()
            self.visits[vid] = {
                "id": vid,
                "officeId": office_id,
                "studentName": sample["studentName"],
                "className": sample["className"],
                "visitDate": sample["visitDate"],
                "visitTime": sample["visitTime"],
                "kind": sample["kind"],
                "severity": sample["severity"],
                "status": sample["status"],
                "detail": sample["detail"],
                "treatment": sample["treatment"],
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

    def create_office(
        self,
        staff: dict[str, Any],
        name: str,
        school: str,
        term: str = "",
    ) -> dict[str, Any]:
        clean_term = (term or "").strip()
        if len(clean_term) > 40:
            raise ValueError("Chorak / muddat 40 belgidan oshmasin")

        office_id = str(uuid.uuid4())
        for _ in range(20):
            code = _code(6)
            if not any(o["code"] == code for o in self.offices.values()):
                break
        else:
            code = uuid.uuid4().hex[:6].upper()

        row = {
            "id": office_id,
            "name": name.strip(),
            "school": school.strip(),
            "code": code,
            "term": clean_term,
            "status": "ochiq",
            "staffId": staff["id"],
            "createdAt": _now().isoformat(),
        }
        self.offices[office_id] = row
        return self._enrich_office(row)

    def offices_for_staff(self, staff_id: str) -> list[dict[str, Any]]:
        return sorted(
            [o for o in self.offices.values() if o["staffId"] == staff_id],
            key=lambda o: o["createdAt"],
            reverse=True,
        )

    def office_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.offices.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_visits(self, office_id: str) -> list[dict[str, Any]]:
        rows = [v for v in self.visits.values() if v["officeId"] == office_id]
        rows.sort(
            key=lambda v: (
                v["visitDate"],
                v["visitTime"],
                v["studentName"].lower(),
            ),
            reverse=True,
        )
        return rows

    def _enrich_office(self, office: dict[str, Any]) -> dict[str, Any]:
        return {
            **office,
            "statusLabel": "Ochiq" if office["status"] == "ochiq" else office["status"],
        }

    def _enrich_visit(self, visit: dict[str, Any]) -> dict[str, Any]:
        severity = visit.get("severity") or "yengil"
        return {
            **visit,
            "kindLabel": KIND_LABELS.get(visit["kind"], visit["kind"]),
            "statusLabel": STATUS_LABELS.get(visit["status"], visit["status"]),
            "severity": severity,
            "severityLabel": SEVERITY_LABELS.get(severity, severity),
            "isOpen": visit["status"] == "qabulda",
            "isUrgent": severity in URGENT_SEVERITIES,
            "isMild": severity in MILD_SEVERITIES,
        }

    def add_visit(
        self,
        staff: dict[str, Any],
        office_id: str,
        student_name: str,
        class_name: str,
        visit_date: str,
        visit_time: str = "",
        kind: str = "isitma",
        severity: str = "yengil",
        status: str = "qabulda",
        detail: str = "",
        treatment: str = "",
    ) -> dict[str, Any]:
        office = self.offices.get(office_id)
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Idora topilmadi yoki ruxsat yo‘q")

        clean_student = student_name.strip()
        clean_class = class_name.strip()
        clean_kind = kind.strip().lower()
        clean_severity = severity.strip().lower()
        clean_status = status.strip().lower()
        clean_detail = (detail or "").strip()
        clean_treatment = (treatment or "").strip()

        if len(clean_student) < 2:
            raise ValueError("O‘quvchi ismi juda qisqa")
        if len(clean_student) > 80:
            raise ValueError("O‘quvchi ismi 80 belgidan oshmasin")
        if len(clean_class) < 1:
            raise ValueError("Sinf ko‘rsatilishi shart")
        if len(clean_class) > 20:
            raise ValueError("Sinf 20 belgidan oshmasin")
        if clean_kind not in KINDS:
            raise ValueError(
                "Sabab: isitma / boshi_ogriq / jarohat / allergiya / dori / boshqa"
            )
        if clean_severity not in SEVERITIES:
            raise ValueError("Daraja: yengil / ortacha / shoshilinch")
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: qabulda / davolanmoqda / ota_xabardor / uyga_yuborildi / yopildi"
            )
        if len(clean_detail) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")
        if len(clean_treatment) > 80:
            raise ValueError("Davolash 80 belgidan oshmasin")

        clean_date = _norm_date(visit_date)
        clean_time = _norm_time(visit_time)

        for existing in self.visits.values():
            if (
                existing["officeId"] == office_id
                and existing["visitDate"] == clean_date
                and existing["visitTime"] == clean_time
                and existing["studentName"].lower() == clean_student.lower()
                and existing["kind"] == clean_kind
            ):
                raise ValueError("Shu o‘quvchi, sana, vaqt va sabab allaqachon bor")

        vid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": vid,
            "officeId": office_id,
            "studentName": clean_student,
            "className": clean_class,
            "visitDate": clean_date,
            "visitTime": clean_time,
            "kind": clean_kind,
            "severity": clean_severity,
            "status": clean_status,
            "detail": clean_detail,
            "treatment": clean_treatment,
            "createdAt": now,
            "updatedAt": now,
        }
        self.visits[vid] = row
        return self._enrich_visit(row)

    def set_visit_status(
        self,
        staff: dict[str, Any],
        visit_id: str,
        status: str,
    ) -> dict[str, Any]:
        visit = self.visits.get(visit_id)
        if not visit:
            raise ValueError("Murojaat topilmadi")
        office = self.offices.get(visit["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError(
                "Holat: qabulda / davolanmoqda / ota_xabardor / uyga_yuborildi / yopildi"
            )
        visit["status"] = clean_status
        visit["updatedAt"] = _now().isoformat()
        return self._enrich_visit(visit)

    def delete_visit(self, staff: dict[str, Any], visit_id: str) -> None:
        visit = self.visits.get(visit_id)
        if not visit:
            raise ValueError("Murojaat topilmadi")
        office = self.offices.get(visit["officeId"])
        if not office or office["staffId"] != staff["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.visits[visit_id]

    def _kind_counts(self, visits: list[dict[str, Any]]) -> dict[str, int]:
        counts = {k: 0 for k in KINDS}
        for visit in visits:
            counts[visit["kind"]] = counts.get(visit["kind"], 0) + 1
        return counts

    def _status_counts(self, visits: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for visit in visits:
            counts[visit["status"]] = counts.get(visit["status"], 0) + 1
        return counts

    def _severity_counts(self, visits: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in SEVERITIES}
        for visit in visits:
            sev = visit.get("severity") or "yengil"
            counts[sev] = counts.get(sev, 0) + 1
        return counts

    def public_office_view(self, code: str) -> dict[str, Any] | None:
        office = self.office_by_code(code)
        if not office:
            return None
        person = self.staff.get(office.get("staffId", ""), {})
        visits = [self._enrich_visit(v) for v in self._sorted_visits(office["id"])]
        enriched = self._enrich_office(office)
        return {
            "office": {
                "id": enriched["id"],
                "name": enriched["name"],
                "school": enriched["school"],
                "code": enriched["code"],
                "term": enriched["term"],
                "status": enriched["status"],
                "statusLabel": enriched["statusLabel"],
                "staffName": person.get("name", ""),
            },
            "visits": visits,
            "visitsCount": len(visits),
            "openCount": sum(1 for v in visits if v["status"] == "qabulda"),
            "urgentCount": sum(1 for v in visits if v["severity"] == "shoshilinch"),
            "sentHomeCount": sum(1 for v in visits if v["status"] == "uyga_yuborildi"),
            "closedCount": sum(1 for v in visits if v["status"] == "yopildi"),
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "kindCounts": self._kind_counts(visits),
            "statusCounts": self._status_counts(visits),
            "severityCounts": self._severity_counts(visits),
        }

    def staff_office(self, staff: dict[str, Any]) -> dict[str, Any]:
        offices = self.offices_for_staff(staff["id"])
        payload = []
        for office in offices:
            visits = [self._enrich_visit(v) for v in self._sorted_visits(office["id"])]
            enriched = self._enrich_office(office)
            payload.append(
                {
                    **enriched,
                    "visits": visits,
                    "visitsCount": len(visits),
                    "openCount": sum(1 for v in visits if v["status"] == "qabulda"),
                    "urgentCount": sum(
                        1 for v in visits if v["severity"] == "shoshilinch"
                    ),
                    "sentHomeCount": sum(
                        1 for v in visits if v["status"] == "uyga_yuborildi"
                    ),
                    "closedCount": sum(1 for v in visits if v["status"] == "yopildi"),
                    "kindCounts": self._kind_counts(visits),
                    "statusCounts": self._status_counts(visits),
                    "severityCounts": self._severity_counts(visits),
                }
            )
        return {
            "staff": staff,
            "offices": payload,
            "kinds": KINDS,
            "kindLabels": KIND_LABELS,
            "severities": SEVERITIES,
            "severityLabels": SEVERITY_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
