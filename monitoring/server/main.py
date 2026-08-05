"""MONITORING — maktab tizimlari monitoring web API + UI."""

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
    LEVEL_LABELS,
    LEVELS,
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="MONITORING",
    version="1.0.0",
    description="Maktab tizimlari monitoringi — turniket, kamera va hodisalar",
)


class StaffRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class BoardIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class EntryIn(BaseModel):
    boardId: str
    number: str = Field(min_length=1, max_length=40)
    title: str = Field(min_length=2, max_length=120)
    kind: str = Field(default="turniket", max_length=24)
    level: str = Field(default="orta", max_length=24)
    dueDate: str = Field(min_length=8, max_length=12)
    status: str = Field(default="ochiq", max_length=24)
    scope: str = Field(min_length=1, max_length=80)
    detail: str = Field(default="", max_length=300)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=24)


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
    return {"ok": True, "app": "MONITORING", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "kinds": KINDS,
        "kindLabels": KIND_LABELS,
        "levels": LEVELS,
        "levelLabels": LEVEL_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoBoardCode": "7AMNTR",
        "boardsCount": len(store.boards),
        "entriesCount": len(store.entries),
    }


@app.post("/api/staff/register")
def register_staff(body: StaffRegisterIn) -> dict[str, Any]:
    return store.register_staff(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    person = _auth(authorization)
    return store.staff_boards(person)


@app.post("/api/boards")
def create_board(
    body: BoardIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.create_board(person, body.name, body.school, body.term)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"board": row}


@app.post("/api/entries")
def create_entry(
    body: EntryIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_entry(
            person,
            body.boardId,
            body.number,
            body.title,
            body.kind,
            body.level,
            body.dueDate,
            body.status,
            body.scope,
            body.detail,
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
        row = store.set_entry_status(person, entry_id, body.status)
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


@app.get("/api/public/board/{code}")
def public_board(code: str) -> dict[str, Any]:
    view = store.public_board_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Jurnal kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
