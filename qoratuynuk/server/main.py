"""QORATUYNUK — maktab qora tuynuk kuzatuvi jurnali web API + UI."""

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
    PILLAR_LABELS,
    PILLARS,
    RATING_MAX,
    RATING_MIN,
    RHYTHM_LABELS,
    RHYTHMS,
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="QORATUYNUK",
    version="1.0.0",
    description="Maktab qora tuynuk kuzatuvi jurnali — voqea ufqqi, akkresiya diski, gravitatsion linza va jet",
)


class TeacherRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class PanelIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    className: str = Field(default="", max_length=40)
    term: str = Field(default="", max_length=40)


class EntryIn(BaseModel):
    panelId: str
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    kind: str = Field(default="boshqa", max_length=32)
    rhythm: str = Field(default="boshqa", max_length=24)
    pillar: str = Field(default="kuzatuvchi", max_length=24)
    date: str = Field(default="", max_length=40)
    className: str = Field(min_length=1, max_length=40)
    author: str = Field(min_length=2, max_length=80)
    rating: int = Field(default=3, ge=RATING_MIN, le=RATING_MAX)
    practice: str = Field(min_length=5, max_length=240)
    nextStep: str = Field(min_length=5, max_length=200)
    status: str = Field(default="kutilmoqda", max_length=24)
    contact: str = Field(min_length=5, max_length=80)
    notes: str = Field(min_length=5, max_length=800)


class PublicEntryIn(BaseModel):
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    kind: str = Field(default="boshqa", max_length=32)
    rhythm: str = Field(default="boshqa", max_length=24)
    pillar: str = Field(default="kuzatuvchi", max_length=24)
    date: str = Field(default="", max_length=40)
    className: str = Field(min_length=1, max_length=40)
    author: str = Field(min_length=2, max_length=80)
    rating: int = Field(default=3, ge=RATING_MIN, le=RATING_MAX)
    practice: str = Field(min_length=5, max_length=240)
    nextStep: str = Field(min_length=5, max_length=200)
    contact: str = Field(min_length=5, max_length=80)
    notes: str = Field(min_length=5, max_length=800)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=24)
    rating: int | None = Field(default=None, ge=RATING_MIN, le=RATING_MAX)
    notes: str | None = Field(default=None, max_length=800)
    practice: str | None = Field(default=None, max_length=240)
    nextStep: str | None = Field(default=None, max_length=200)


def _auth(authorization: str | None) -> dict[str, Any]:
    token = None
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1].strip()
    person = store.teacher_from_token(token)
    if not person:
        raise HTTPException(status_code=401, detail="Avtorizatsiya kerak")
    return person


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"ok": True, "app": "QORATUYNUK", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "pillars": PILLARS,
        "pillarLabels": PILLAR_LABELS,
        "kinds": KINDS,
        "kindLabels": KIND_LABELS,
        "rhythms": RHYTHMS,
        "rhythmLabels": RHYTHM_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "ratingMin": RATING_MIN,
        "ratingMax": RATING_MAX,
        "demoPanelCode": "7AQOR",
        "panelsCount": len(store.panels),
        "talkCount": len(store.entries),
    }


@app.post("/api/teachers/register")
def register_teacher(body: TeacherRegisterIn) -> dict[str, Any]:
    return store.register_teacher(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    person = _auth(authorization)
    return store.teacher_panels(person)


@app.post("/api/panels")
def create_panel(
    body: PanelIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.create_panel(
            person, body.name, body.school, body.className, body.term
        )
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
        row = store.add_entry_teacher(
            person,
            body.panelId,
            body.title,
            body.kind,
            body.rhythm,
            body.pillar,
            body.date,
            body.className,
            body.author,
            body.rating,
            body.practice,
            body.nextStep,
            body.contact,
            body.notes,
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
            body.rating,
            body.notes,
            body.practice,
            body.nextStep,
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
            body.rhythm,
            body.pillar,
            body.date,
            body.className,
            body.author,
            body.rating,
            body.practice,
            body.nextStep,
            body.contact,
            body.notes,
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
