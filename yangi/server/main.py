"""YAGI web API + demo UI."""

from __future__ import annotations

import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Literal

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .blood import BLOOD_TYPES
from .matching import find_matching_donors
from .store import CITIES, PLANS, store

STATIC = Path(__file__).parent / "static"

app = FastAPI(title="YAGI", version="1.0.0", description="Qon donorlari va bemorlarni bog‘lovchi platforma")


class OtpSendIn(BaseModel):
    phone: str


class OtpVerifyIn(BaseModel):
    phone: str
    code: str


class ProfileIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    role: Literal["donor", "patient", "hospital"]
    bloodType: str | None = None
    city: str
    lat: float
    lng: float


class RequestIn(BaseModel):
    bloodType: str
    units: int = Field(ge=1, le=20, default=1)
    hospitalName: str
    city: str
    lat: float
    lng: float
    urgency: Literal["normal", "urgent", "critical"] = "normal"
    boosted: bool = False
    radiusKm: float = 15
    note: str = ""


class PlanIn(BaseModel):
    plan: Literal["free", "boost", "hospital_pro", "donor_plus"]
    boostRequestId: str | None = None


def _auth(authorization: str | None) -> dict[str, Any]:
    token = None
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1].strip()
    user = store.user_from_token(token)
    if not user:
        raise HTTPException(status_code=401, detail="Avtorizatsiya kerak")
    return user


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"ok": True, "app": "YAGI", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "bloodTypes": BLOOD_TYPES,
        "cities": CITIES,
        "plans": PLANS,
        "donorsCount": len(store.donors),
    }


@app.post("/api/auth/otp")
def send_otp(body: OtpSendIn) -> dict[str, Any]:
    return store.send_otp(body.phone)


@app.post("/api/auth/verify")
def verify_otp(body: OtpVerifyIn) -> dict[str, Any]:
    result = store.verify_otp(body.phone, body.code)
    if not result:
        raise HTTPException(status_code=400, detail="OTP noto‘g‘ri yoki muddati tugagan")
    return result


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    return {"user": _auth(authorization)}


@app.post("/api/me/profile")
def complete_profile(
    body: ProfileIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    user = _auth(authorization)
    if body.bloodType and body.bloodType not in BLOOD_TYPES:
        raise HTTPException(status_code=400, detail="Noto‘g‘ri qon guruhi")
    if body.role == "donor" and not body.bloodType:
        raise HTTPException(status_code=400, detail="Donor uchun qon guruhi majburiy")
    updated = store.complete_profile(user, body.model_dump())
    return {"user": updated}


@app.get("/api/donors")
def list_donors() -> dict[str, Any]:
    public = [
        {
            "id": d["id"],
            "name": d["name"],
            "bloodType": d.get("bloodType"),
            "city": d["city"],
            "available": d["available"],
            "plan": d["plan"],
            "verified": d["verified"],
        }
        for d in store.donors
        if d.get("available")
    ]
    return {"donors": public}


@app.get("/api/requests")
def list_requests(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    user = _auth(authorization)
    mine = [r for r in store.requests if r["requesterId"] == user["id"]]
    return {"requests": mine}


@app.post("/api/requests")
def create_request(
    body: RequestIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    user = _auth(authorization)
    if not user.get("name"):
        raise HTTPException(status_code=400, detail="Avval profilni to‘ldiring")
    if body.bloodType not in BLOOD_TYPES:
        raise HTTPException(status_code=400, detail="Noto‘g‘ri qon guruhi")

    radius = 50.0 if body.boosted or user.get("plan") == "hospital_pro" else float(body.radiusKm)
    request = {
        "id": f"r_{uuid.uuid4().hex[:8]}",
        "requesterId": user["id"],
        "requesterName": user["name"],
        "role": user["role"],
        "bloodType": body.bloodType,
        "units": body.units,
        "hospitalName": body.hospitalName,
        "city": body.city,
        "lat": body.lat,
        "lng": body.lng,
        "urgency": body.urgency,
        "status": "open",
        "boosted": body.boosted,
        "radiusKm": radius,
        "note": body.note,
        "createdAt": datetime.now(timezone.utc).isoformat(),
        "matchedDonorIds": [],
    }
    matches = find_matching_donors(request, store.donors)
    limit = 12 if request["boosted"] else 6
    request["matchedDonorIds"] = [m["donor"]["id"] for m in matches[:limit]]
    request["status"] = "matched" if matches else "open"
    store.requests.insert(0, request)
    return {"request": request, "matches": matches[:limit]}


@app.post("/api/plans/apply")
def apply_plan(
    body: PlanIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    user = _auth(authorization)
    if body.plan == "boost" and body.boostRequestId:
        for req in store.requests:
            if req["id"] == body.boostRequestId and req["requesterId"] == user["id"]:
                req["boosted"] = True
                req["radiusKm"] = max(float(req["radiusKm"]), 50.0)
                matches = find_matching_donors(req, store.donors)
                req["matchedDonorIds"] = [m["donor"]["id"] for m in matches[:12]]
                req["status"] = "matched" if matches else req["status"]
                return {"request": req, "matches": matches[:12], "user": user}
        raise HTTPException(status_code=404, detail="So‘rov topilmadi")

    user["plan"] = body.plan
    if body.plan == "hospital_pro":
        user["verified"] = True
    if user.get("role") == "donor":
        store.donors = [user if d["id"] == user["id"] else d for d in store.donors]
    return {"user": user}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
