"""UCHRASHUV — ota-ona uchrashuvlari web API + UI."""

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
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="UCHRASHUV",
    version="1.0.0",
    description="Ota-ona uchrashuvlari — ota-onalar va o‘qituvchilar uchun",
)


class TeacherRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class BoardIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class MeetingIn(BaseModel):
    boardId: str
    title: str = Field(min_length=2, max_length=100)
    kind: str = Field(min_length=2, max_length=20)
    meetDate: str = Field(min_length=8, max_length=12)
    meetTime: str = Field(min_length=4, max_length=5)
    durationMins: int = Field(default=20, ge=5, le=180)
    room: str = Field(default="", max_length=80)
    teacherName: str = Field(default="", max_length=80)
    status: str = Field(default="ochiq", max_length=20)
    note: str = Field(default="", max_length=300)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=20)


def _auth(authorization: str | None) -> dict[str, Any]:
    token = None
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1].strip()
    teacher = store.teacher_from_token(token)
    if not teacher:
        raise HTTPException(status_code=401, detail="Avtorizatsiya kerak")
    return teacher


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"ok": True, "app": "UCHRASHUV", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "kinds": KINDS,
        "kindLabels": KIND_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoBoardCode": "7AUCHR",
        "boardsCount": len(store.boards),
        "meetingsCount": len(store.meetings),
    }


@app.post("/api/teachers/register")
def register_teacher(body: TeacherRegisterIn) -> dict[str, Any]:
    return store.register_teacher(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    teacher = _auth(authorization)
    return store.teacher_desk(teacher)


@app.post("/api/boards")
def create_board(
    body: BoardIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        row = store.create_board(teacher, body.name, body.school, body.term)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"board": row}


@app.post("/api/meetings")
def create_meeting(
    body: MeetingIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        row = store.add_meeting(
            teacher,
            body.boardId,
            body.title,
            body.kind,
            body.meetDate,
            body.meetTime,
            body.durationMins,
            body.room,
            body.teacherName,
            body.status,
            body.note,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"meeting": row}


@app.patch("/api/meetings/{meeting_id}/status")
def patch_meeting_status(
    meeting_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        row = store.set_meeting_status(teacher, meeting_id, body.status)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"meeting": row}


@app.delete("/api/meetings/{meeting_id}")
def remove_meeting(
    meeting_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        store.delete_meeting(teacher, meeting_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/board/{code}")
def public_board(code: str) -> dict[str, Any]:
    view = store.public_board_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Jadval kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
