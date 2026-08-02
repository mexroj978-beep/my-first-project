"""RUXSAT — maktab ruxsatnomalari web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import (
    REASON_LABELS,
    REASONS,
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="RUXSAT",
    version="1.0.0",
    description="Maktab ruxsatnomalari — erta chiqish va darsdan ozod qilish",
)


class StaffRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class OfficeIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class PermitIn(BaseModel):
    officeId: str
    studentName: str = Field(min_length=2, max_length=80)
    className: str = Field(min_length=1, max_length=20)
    leaveDate: str = Field(min_length=8, max_length=12)
    leaveTime: str = Field(default="", max_length=8)
    reason: str = Field(default="erta_chiqish", max_length=20)
    status: str = Field(default="kutilmoqda", max_length=20)
    note: str = Field(default="", max_length=300)
    parentPhone: str = Field(default="", max_length=20)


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
    return {"ok": True, "app": "RUXSAT", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "reasons": REASONS,
        "reasonLabels": REASON_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoOfficeCode": "7ARXST",
        "officesCount": len(store.offices),
        "permitsCount": len(store.permits),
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


@app.post("/api/permits")
def create_permit(
    body: PermitIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_permit(
            person,
            body.officeId,
            body.studentName,
            body.className,
            body.leaveDate,
            body.leaveTime,
            body.reason,
            body.status,
            body.note,
            body.parentPhone,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"permit": row}


@app.patch("/api/permits/{permit_id}/status")
def patch_permit_status(
    permit_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.set_permit_status(person, permit_id, body.status)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"permit": row}


@app.delete("/api/permits/{permit_id}")
def remove_permit(
    permit_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        store.delete_permit(person, permit_id)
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
