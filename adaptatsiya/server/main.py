"""ADAPTATSIYA — yangi o‘quvchi moslashuv web API + UI."""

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
    NEED_LABELS,
    NEEDS,
    PRIORITIES,
    PRIORITY_LABELS,
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="ADAPTATSIYA",
    version="1.0.0",
    description="Yangi o‘quvchi moslashuvi — tanishuv, mentor va fan yetkazib olish",
)


class CoordinatorRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class PanelIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class EntryIn(BaseModel):
    panelId: str
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    kind: str = Field(default="tanishuv", max_length=24)
    need: str = Field(default="boshqa", max_length=24)
    date: str = Field(default="", max_length=40)
    student: str = Field(min_length=2, max_length=80)
    className: str = Field(min_length=1, max_length=40)
    specialist: str = Field(min_length=2, max_length=80)
    score: int | None = Field(default=None, ge=1, le=5)
    priority: str = Field(default="oddiy", max_length=16)
    status: str = Field(default="yangi", max_length=24)
    contact: str = Field(min_length=5, max_length=80)
    notes: str = Field(min_length=5, max_length=800)
    conclusion: str = Field(default="", max_length=600)


class PublicEntryIn(BaseModel):
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    kind: str = Field(default="tanishuv", max_length=24)
    need: str = Field(default="boshqa", max_length=24)
    date: str = Field(default="", max_length=40)
    student: str = Field(min_length=2, max_length=80)
    className: str = Field(min_length=1, max_length=40)
    specialist: str = Field(min_length=2, max_length=80)
    score: int | None = Field(default=None, ge=1, le=5)
    priority: str = Field(default="oddiy", max_length=16)
    contact: str = Field(min_length=5, max_length=80)
    notes: str = Field(min_length=5, max_length=800)
    conclusion: str = Field(default="", max_length=600)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=24)
    priority: str | None = Field(default=None, max_length=16)
    score: int | None = Field(default=None, ge=1, le=5)
    conclusion: str | None = Field(default=None, max_length=600)


def _auth(authorization: str | None) -> dict[str, Any]:
    token = None
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1].strip()
    person = store.coordinator_from_token(token)
    if not person:
        raise HTTPException(status_code=401, detail="Avtorizatsiya kerak")
    return person


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"ok": True, "app": "ADAPTATSIYA", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "kinds": KINDS,
        "kindLabels": KIND_LABELS,
        "needs": NEEDS,
        "needLabels": NEED_LABELS,
        "priorities": PRIORITIES,
        "priorityLabels": PRIORITY_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "scoreMin": 1,
        "scoreMax": 5,
        "demoPanelCode": "7AADPT",
        "panelsCount": len(store.panels),
        "recordsCount": len(store.entries),
    }


@app.post("/api/coordinators/register")
def register_coordinator(body: CoordinatorRegisterIn) -> dict[str, Any]:
    return store.register_coordinator(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    person = _auth(authorization)
    return store.coordinator_panels(person)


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
        row = store.add_entry_coordinator(
            person,
            body.panelId,
            body.title,
            body.kind,
            body.need,
            body.date,
            body.student,
            body.className,
            body.specialist,
            body.score,
            body.priority,
            body.contact,
            body.notes,
            body.conclusion,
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
            body.priority,
            body.score,
            body.conclusion,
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
        raise HTTPException(status_code=404, detail="Panel kodi topilmadi")
    return view


@app.post("/api/public/panel/{code}/entries")
def public_submit(code: str, body: PublicEntryIn) -> dict[str, Any]:
    try:
        row = store.add_entry_public(
            code,
            body.title,
            body.kind,
            body.need,
            body.date,
            body.student,
            body.className,
            body.specialist,
            body.score,
            body.priority,
            body.contact,
            body.notes,
            body.conclusion,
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
