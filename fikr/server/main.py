"""FIKR — ota-ona fikr paneli web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import (
    SEGMENT_LABELS,
    SEGMENTS,
    STATUS_LABELS,
    STATUSES,
    THEME_LABELS,
    THEMES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="FIKR",
    version="1.0.0",
    description="Ota-ona fikr paneli — NPS tavsiya balli va javoblar",
)


class CoordinatorRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class BoardIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class FeedbackIn(BaseModel):
    boardId: str
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    theme: str = Field(default="dars", max_length=24)
    nps: int = Field(default=7, ge=0, le=10)
    status: str = Field(default="yangi", max_length=24)
    authorName: str = Field(min_length=2, max_length=80)
    contact: str = Field(min_length=5, max_length=80)
    body: str = Field(min_length=5, max_length=800)


class PublicFeedbackIn(BaseModel):
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    theme: str = Field(default="dars", max_length=24)
    nps: int = Field(default=7, ge=0, le=10)
    authorName: str = Field(min_length=2, max_length=80)
    contact: str = Field(min_length=5, max_length=80)
    body: str = Field(min_length=5, max_length=800)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=24)
    reply: str | None = Field(default=None, max_length=600)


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
    return {"ok": True, "app": "FIKR", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "themes": THEMES,
        "themeLabels": THEME_LABELS,
        "segments": SEGMENTS,
        "segmentLabels": SEGMENT_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "npsMin": 0,
        "npsMax": 10,
        "demoBoardCode": "7AFIKR",
        "boardsCount": len(store.boards),
        "feedbacksCount": len(store.feedbacks),
    }


@app.post("/api/coordinators/register")
def register_coordinator(body: CoordinatorRegisterIn) -> dict[str, Any]:
    return store.register_coordinator(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    person = _auth(authorization)
    return store.coordinator_boards(person)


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


@app.post("/api/feedbacks")
def create_feedback(
    body: FeedbackIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_feedback_coordinator(
            person,
            body.boardId,
            body.title,
            body.theme,
            body.nps,
            body.authorName,
            body.contact,
            body.body,
            body.number,
            body.status,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"feedback": row}


@app.patch("/api/feedbacks/{feedback_id}/status")
def patch_feedback_status(
    feedback_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.set_feedback_status(person, feedback_id, body.status, body.reply)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"feedback": row}


@app.delete("/api/feedbacks/{feedback_id}")
def remove_feedback(
    feedback_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        store.delete_feedback(person, feedback_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/board/{code}")
def public_board(code: str) -> dict[str, Any]:
    view = store.public_board_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Panel kodi topilmadi")
    return view


@app.post("/api/public/board/{code}/feedbacks")
def public_submit(code: str, body: PublicFeedbackIn) -> dict[str, Any]:
    try:
        row = store.add_feedback_public(
            code,
            body.title,
            body.theme,
            body.nps,
            body.authorName,
            body.contact,
            body.body,
            body.number,
        )
    except ValueError as exc:
        detail = str(exc)
        status = 404 if "topilmadi" in detail.lower() else 400
        raise HTTPException(status_code=status, detail=detail) from exc
    return {"feedback": row}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
