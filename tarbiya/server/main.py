"""TARBIYA — maktab tarbiya jurnali web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import (
    ACTIVITY_TYPE_LABELS,
    ACTIVITY_TYPES,
    PRIORITIES,
    PRIORITY_LABELS,
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="TARBIYA",
    version="1.0.0",
    description="Maktab tarbiya jurnali — suhbat, tadbir va qadriyat yozuvlari",
)


class StaffRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class PanelIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class EntryIn(BaseModel):
    panelId: str
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=3, max_length=120)
    activityType: str = Field(default="suhbat", max_length=32)
    eventDate: str = Field(min_length=1, max_length=40)
    studentName: str = Field(min_length=1, max_length=80)
    className: str = Field(min_length=1, max_length=40)
    direction: str = Field(min_length=1, max_length=120)
    mentorName: str = Field(min_length=1, max_length=80)
    priority: str = Field(default="oddiy", max_length=16)
    status: str = Field(default="yangi", max_length=24)
    contact: str = Field(min_length=5, max_length=80)
    note: str = Field(min_length=3, max_length=800)


class PublicEntryIn(BaseModel):
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=3, max_length=120)
    activityType: str = Field(default="suhbat", max_length=32)
    eventDate: str = Field(min_length=1, max_length=40)
    studentName: str = Field(min_length=1, max_length=80)
    className: str = Field(min_length=1, max_length=40)
    direction: str = Field(min_length=1, max_length=120)
    mentorName: str = Field(min_length=1, max_length=80)
    priority: str = Field(default="oddiy", max_length=16)
    contact: str = Field(min_length=5, max_length=80)
    note: str = Field(min_length=3, max_length=800)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=24)
    action: str | None = Field(default=None, max_length=600)
    priority: str | None = Field(default=None, max_length=16)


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
    return {"ok": True, "app": "TARBIYA", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "activityTypes": ACTIVITY_TYPES,
        "activityTypeLabels": ACTIVITY_TYPE_LABELS,
        "priorities": PRIORITIES,
        "priorityLabels": PRIORITY_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoPanelCode": "7ATRBY",
        "panelsCount": len(store.panels),
        "entriesCount": len(store.entries),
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


@app.post("/api/entries")
def create_entry(
    body: EntryIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_entry_staff(
            person,
            body.panelId,
            body.title,
            body.activityType,
            body.eventDate,
            body.studentName,
            body.className,
            body.direction,
            body.mentorName,
            body.priority,
            body.contact,
            body.note,
            body.number,
            body.status,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"entry": row}


@app.patch("/api/entries/{entry_id}/status")
def patch_entry_status(
    entry_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.set_entry_status(
            person,
            entry_id,
            body.status,
            body.action,
            body.priority,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"entry": row}


@app.delete("/api/entries/{entry_id}")
def remove_entry(
    entry_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        store.delete_entry(person, entry_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/panel/{code}")
def public_panel(code: str) -> dict[str, Any]:
    view = store.public_panel_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Jurnal kodi topilmadi")
    return view


@app.post("/api/public/panel/{code}/entries")
def public_submit(code: str, body: PublicEntryIn) -> dict[str, Any]:
    try:
        row = store.add_entry_public(
            code,
            body.title,
            body.activityType,
            body.eventDate,
            body.studentName,
            body.className,
            body.direction,
            body.mentorName,
            body.priority,
            body.contact,
            body.note,
            body.number,
        )
    except ValueError as exc:
        detail = str(exc)
        status = 404 if "topilmadi" in detail.lower() else 400
        raise HTTPException(status_code=status, detail=detail) from exc
    return {"entry": row}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
