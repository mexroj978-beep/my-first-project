"""IMTIHON — maktab imtihon jadvali web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import STATUS_LABELS, STATUSES, TYPE_LABELS, EXAM_TYPES, store

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="IMTIHON",
    version="1.0.0",
    description="Maktab imtihon jadvalini ota-onalar va o‘qituvchilar uchun bir joyda",
)


class TeacherRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class BoardIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)


class ExamIn(BaseModel):
    boardId: str
    subject: str = Field(min_length=2, max_length=80)
    klass: str = Field(min_length=1, max_length=20)
    examDate: str = Field(min_length=8, max_length=12)
    examType: str = Field(min_length=2, max_length=20)
    status: str = Field(default="rejalashtirilgan", max_length=30)
    room: str = Field(default="", max_length=40)
    note: str = Field(default="", max_length=300)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=30)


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
    return {"ok": True, "app": "IMTIHON", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "types": EXAM_TYPES,
        "typeLabels": TYPE_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoBoardCode": "7AIMTN",
        "boardsCount": len(store.boards),
        "examsCount": len(store.exams),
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
    row = store.create_board(teacher, body.name, body.school)
    return {"board": row}


@app.post("/api/exams")
def create_exam(
    body: ExamIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        row = store.add_exam(
            teacher,
            body.boardId,
            body.subject,
            body.klass,
            body.examDate,
            body.examType,
            body.status,
            body.room,
            body.note,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"exam": row}


@app.patch("/api/exams/{exam_id}/status")
def patch_exam_status(
    exam_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        row = store.set_exam_status(teacher, exam_id, body.status)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"exam": row}


@app.delete("/api/exams/{exam_id}")
def remove_exam(
    exam_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        store.delete_exam(teacher, exam_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/board/{code}")
def public_board(code: str) -> dict[str, Any]:
    view = store.public_board_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Imtihon doskasi kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
