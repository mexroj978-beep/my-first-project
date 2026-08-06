"""YUKLAMA — o‘qituvchi dars yuklamasi web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import (
    DEFAULT_STAVKA_HOURS,
    STATUS_LABELS,
    STATUSES,
    SUBJECT_LABELS,
    SUBJECTS,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="YUKLAMA",
    version="1.0.0",
    description="O‘qituvchi dars yuklamasi — soat, stavka va ortiqcha yuklama",
)


class StaffRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class PanelIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class LoadIn(BaseModel):
    panelId: str
    number: str = Field(default="", max_length=40)
    teacherName: str = Field(min_length=2, max_length=80)
    subject: str = Field(default="matematika", max_length=24)
    className: str = Field(min_length=1, max_length=80)
    weeklyHours: float = Field(default=18, ge=0.5, le=40)
    stavkaHours: float = Field(default=DEFAULT_STAVKA_HOURS, ge=0.5, le=40)
    status: str = Field(default="reja", max_length=24)
    contact: str = Field(min_length=5, max_length=80)
    note: str = Field(min_length=3, max_length=800)


class PublicLoadIn(BaseModel):
    number: str = Field(default="", max_length=40)
    teacherName: str = Field(min_length=2, max_length=80)
    subject: str = Field(default="matematika", max_length=24)
    className: str = Field(min_length=1, max_length=80)
    weeklyHours: float = Field(default=18, ge=0.5, le=40)
    stavkaHours: float = Field(default=DEFAULT_STAVKA_HOURS, ge=0.5, le=40)
    contact: str = Field(min_length=5, max_length=80)
    note: str = Field(min_length=3, max_length=800)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=24)
    action: str | None = Field(default=None, max_length=600)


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
    return {"ok": True, "app": "YUKLAMA", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "subjects": SUBJECTS,
        "subjectLabels": SUBJECT_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "defaultStavkaHours": DEFAULT_STAVKA_HOURS,
        "demoPanelCode": "7AYKLM",
        "panelsCount": len(store.panels),
        "loadsCount": len(store.loads),
    }


@app.post("/api/staff/register")
def register_staff(body: StaffRegisterIn) -> dict[str, Any]:
    return store.register_staff(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    person = _auth(authorization)
    return store.staff_panels(person)


@app.post("/api/panels")
def create_panel(
    body: PanelIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.create_panel(person, body.name, body.school, body.term)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"panel": row}


@app.post("/api/loads")
def create_load(
    body: LoadIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_load_staff(
            person,
            body.panelId,
            body.teacherName,
            body.subject,
            body.className,
            body.weeklyHours,
            body.stavkaHours,
            body.contact,
            body.note,
            body.number,
            body.status,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"load": row}


@app.patch("/api/loads/{load_id}/status")
def patch_load_status(
    load_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.set_load_status(person, load_id, body.status, body.action)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"load": row}


@app.delete("/api/loads/{load_id}")
def remove_load(
    load_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        store.delete_load(person, load_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/panel/{code}")
def public_panel(code: str) -> dict[str, Any]:
    view = store.public_panel_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Panel kodi topilmadi")
    return view


@app.post("/api/public/panel/{code}/loads")
def public_submit(code: str, body: PublicLoadIn) -> dict[str, Any]:
    try:
        row = store.add_load_public(
            code,
            body.teacherName,
            body.subject,
            body.className,
            body.weeklyHours,
            body.stavkaHours,
            body.contact,
            body.note,
            body.number,
        )
    except ValueError as exc:
        detail = str(exc)
        status = 404 if "topilmadi" in detail.lower() else 400
        raise HTTPException(status_code=status, detail=detail) from exc
    return {"load": row}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
