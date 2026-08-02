"""NAVBAT — maktab navbatchiligi web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import (
    KIND_LABELS,
    KINDS,
    SHIFT_LABELS,
    SHIFTS,
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="NAVBAT",
    version="1.0.0",
    description="Maktab navbatchiligi — o‘quvchi navbatlari jurnali",
)


class StaffRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class OfficeIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class DutyIn(BaseModel):
    officeId: str
    studentName: str = Field(min_length=2, max_length=80)
    className: str = Field(min_length=1, max_length=20)
    dutyDate: str = Field(min_length=8, max_length=12)
    dutyTime: str = Field(default="", max_length=8)
    kind: str = Field(default="kirish", max_length=20)
    shift: str = Field(default="ertalab", max_length=20)
    status: str = Field(default="rejalashtirilgan", max_length=20)
    detail: str = Field(default="", max_length=300)
    partner: str = Field(default="", max_length=80)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=20)


def _auth(authorization: str | None) -> dict[str, Any]:
    token = None
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1].strip()
    person = store.staff_from_token(token)
    if not person:
        raise HTTPException(status_code=401, detail="Avtorizatsiya kerak")
    return person


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"ok": True, "app": "NAVBAT", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "kinds": KINDS,
        "kindLabels": KIND_LABELS,
        "shifts": SHIFTS,
        "shiftLabels": SHIFT_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoOfficeCode": "7ANAVB",
        "officesCount": len(store.offices),
        "dutiesCount": len(store.duties),
    }


@app.post("/api/staff/register")
def register_staff(body: StaffRegisterIn) -> dict[str, Any]:
    return store.register_staff(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    person = _auth(authorization)
    return store.staff_office(person)


@app.post("/api/offices")
def create_office(
    body: OfficeIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.create_office(person, body.name, body.school, body.term)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"office": row}


@app.post("/api/duties")
def create_duty(
    body: DutyIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_duty(
            person,
            body.officeId,
            body.studentName,
            body.className,
            body.dutyDate,
            body.dutyTime,
            body.kind,
            body.shift,
            body.status,
            body.detail,
            body.partner,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"duty": row}


@app.patch("/api/duties/{duty_id}/status")
def patch_duty_status(
    duty_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.set_duty_status(person, duty_id, body.status)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"duty": row}


@app.delete("/api/duties/{duty_id}")
def remove_duty(
    duty_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        store.delete_duty(person, duty_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/office/{code}")
def public_office(code: str) -> dict[str, Any]:
    view = store.public_office_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Idora kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
