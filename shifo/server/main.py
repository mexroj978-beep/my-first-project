"""SHIFO — maktab tibbiy punkti web API + UI."""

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
    SEVERITY_LABELS,
    SEVERITIES,
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="SHIFO",
    version="1.0.0",
    description="Maktab tibbiy punkti — o‘quvchi murojaatlari jurnali",
)


class StaffRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class OfficeIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class VisitIn(BaseModel):
    officeId: str
    studentName: str = Field(min_length=2, max_length=80)
    className: str = Field(min_length=1, max_length=20)
    visitDate: str = Field(min_length=8, max_length=12)
    visitTime: str = Field(default="", max_length=8)
    kind: str = Field(default="isitma", max_length=20)
    severity: str = Field(default="yengil", max_length=20)
    status: str = Field(default="qabulda", max_length=20)
    detail: str = Field(default="", max_length=300)
    treatment: str = Field(default="", max_length=80)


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
    return {"ok": True, "app": "SHIFO", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "kinds": KINDS,
        "kindLabels": KIND_LABELS,
        "severities": SEVERITIES,
        "severityLabels": SEVERITY_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoOfficeCode": "7ASHFO",
        "officesCount": len(store.offices),
        "visitsCount": len(store.visits),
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


@app.post("/api/visits")
def create_visit(
    body: VisitIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_visit(
            person,
            body.officeId,
            body.studentName,
            body.className,
            body.visitDate,
            body.visitTime,
            body.kind,
            body.severity,
            body.status,
            body.detail,
            body.treatment,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"visit": row}


@app.patch("/api/visits/{visit_id}/status")
def patch_visit_status(
    visit_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.set_visit_status(person, visit_id, body.status)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"visit": row}


@app.delete("/api/visits/{visit_id}")
def remove_visit(
    visit_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        store.delete_visit(person, visit_id)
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
