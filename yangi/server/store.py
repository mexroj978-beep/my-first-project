"""Xotira ichidagi demo ma'lumotlar ombori."""

from __future__ import annotations

import secrets
import time
import uuid
from copy import deepcopy
from typing import Any

DEMO_DONORS: list[dict[str, Any]] = [
    {
        "id": "d1",
        "phone": "+998901112233",
        "name": "Aziza Karimova",
        "role": "donor",
        "bloodType": "O-",
        "city": "Toshkent",
        "lat": 41.3111,
        "lng": 69.2797,
        "available": True,
        "plan": "donor_plus",
        "verified": True,
        "createdAt": "2026-06-01T10:00:00Z",
    },
    {
        "id": "d2",
        "phone": "+998901112244",
        "name": "Jasur Rahimov",
        "role": "donor",
        "bloodType": "A+",
        "city": "Toshkent",
        "lat": 41.2856,
        "lng": 69.2034,
        "available": True,
        "plan": "free",
        "verified": True,
        "createdAt": "2026-06-12T10:00:00Z",
    },
    {
        "id": "d3",
        "phone": "+998901112255",
        "name": "Dilnoza Yusupova",
        "role": "donor",
        "bloodType": "B+",
        "city": "Toshkent",
        "lat": 41.325,
        "lng": 69.31,
        "available": True,
        "plan": "free",
        "verified": True,
        "createdAt": "2026-07-01T10:00:00Z",
    },
    {
        "id": "d4",
        "phone": "+998901112266",
        "name": "Sardor Aliyev",
        "role": "donor",
        "bloodType": "O+",
        "city": "Toshkent",
        "lat": 41.27,
        "lng": 69.25,
        "available": True,
        "plan": "free",
        "verified": True,
        "createdAt": "2026-07-10T10:00:00Z",
    },
    {
        "id": "d5",
        "phone": "+998901112277",
        "name": "Madina Toshmatova",
        "role": "donor",
        "bloodType": "AB+",
        "city": "Samarqand",
        "lat": 39.66,
        "lng": 66.96,
        "available": True,
        "plan": "donor_plus",
        "verified": True,
        "createdAt": "2026-07-15T10:00:00Z",
    },
]

CITIES = [
    {"name": "Toshkent", "lat": 41.2995, "lng": 69.2401},
    {"name": "Samarqand", "lat": 39.6542, "lng": 66.9597},
    {"name": "Buxoro", "lat": 39.7681, "lng": 64.4556},
    {"name": "Andijon", "lat": 40.7821, "lng": 72.3442},
    {"name": "Namangan", "lat": 40.9983, "lng": 71.6726},
    {"name": "Farg‘ona", "lat": 40.3864, "lng": 71.7864},
    {"name": "Nukus", "lat": 42.4531, "lng": 59.6103},
]

PLANS = [
    {
        "id": "free",
        "name": "Asosiy",
        "priceUzs": 0,
        "period": "bepul",
        "audience": "Donor va bemor",
        "features": ["1 so‘rov/kun", "15 km radius", "Asosiy moslash"],
    },
    {
        "id": "boost",
        "name": "Tezlashtirish",
        "priceUzs": 45000,
        "period": "bir martalik",
        "audience": "Shoshilinch so‘rov",
        "features": ["50 km radius", "Ko‘proq SMS", "Ustuvor tartib"],
        "highlight": True,
    },
    {
        "id": "hospital_pro",
        "name": "Shifoxona Pro",
        "priceUzs": 890000,
        "period": "oylik",
        "audience": "Klinika",
        "features": ["Cheksiz so‘rov", "Analitika", "Tasdiqlangan belgi"],
    },
    {
        "id": "donor_plus",
        "name": "Donor Plus",
        "priceUzs": 29000,
        "period": "oylik",
        "audience": "Faol donorlar",
        "features": ["Yuqori ko‘rinish", "Birinchi navbat", "Statistika"],
    },
]


class Store:
    def __init__(self) -> None:
        self.donors: list[dict[str, Any]] = deepcopy(DEMO_DONORS)
        self.users: dict[str, dict[str, Any]] = {}
        self.sessions: dict[str, str] = {}
        self.otps: dict[str, dict[str, Any]] = {}
        self.requests: list[dict[str, Any]] = []

    def normalize_phone(self, phone: str) -> str:
        digits = "".join(ch for ch in phone if ch.isdigit())
        if digits.startswith("998") and len(digits) == 12:
            return f"+{digits}"
        if len(digits) == 9:
            return f"+998{digits}"
        if digits.startswith("0") and len(digits) == 10:
            return f"+998{digits[1:]}"
        return phone if phone.startswith("+") else f"+{digits}"

    def send_otp(self, phone: str) -> dict[str, Any]:
        normalized = self.normalize_phone(phone)
        code = f"{secrets.randbelow(900000) + 100000}"
        self.otps[normalized] = {"code": code, "expires": time.time() + 5 * 60}
        return {"ok": True, "phone": normalized, "demoCode": code}

    def verify_otp(self, phone: str, code: str) -> dict[str, Any] | None:
        normalized = self.normalize_phone(phone)
        entry = self.otps.get(normalized)
        if not entry:
            return None
        if time.time() > entry["expires"]:
            del self.otps[normalized]
            return None
        if entry["code"] != code.strip():
            return None
        del self.otps[normalized]

        user = next((u for u in self.users.values() if u["phone"] == normalized), None)
        if not user:
            user = {
                "id": f"u_{uuid.uuid4().hex[:8]}",
                "phone": normalized,
                "name": "",
                "role": "patient",
                "city": "Toshkent",
                "lat": 41.2995,
                "lng": 69.2401,
                "available": True,
                "plan": "free",
                "verified": True,
                "createdAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            }
            self.users[user["id"]] = user

        token = secrets.token_urlsafe(24)
        self.sessions[token] = user["id"]
        return {"token": token, "user": user}

    def user_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        uid = self.sessions.get(token)
        if not uid:
            return None
        return self.users.get(uid)

    def complete_profile(self, user: dict[str, Any], payload: dict[str, Any]) -> dict[str, Any]:
        user.update(
            {
                "name": payload["name"],
                "role": payload["role"],
                "bloodType": payload.get("bloodType"),
                "city": payload["city"],
                "lat": payload["lat"],
                "lng": payload["lng"],
                "available": True if payload["role"] == "donor" else user.get("available", True),
            }
        )
        if user["role"] == "donor":
            self.donors = [user] + [d for d in self.donors if d["id"] != user["id"]]
        return user


store = Store()
