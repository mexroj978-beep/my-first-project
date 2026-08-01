"""XABAR — maktab e'lonlari web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import CATEGORIES, CATEGORY_LABELS, store

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="XABAR",
    version="1.0.0",
    description="Maktab e'lonlarini o‘qituvchi va ota-onalar uchun bir joyda",
)


class TeacherRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class BoardIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)


class PostIn(BaseModel):
    boardId: str
    title: str = Field(min_length=2, max_length=120)
    body: str = Field(min_length=2, max_length=2000)
    category: str = Field(min_length=2, max_length=20)
    pinned: bool = False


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
    return {"ok": True, "app": "XABAR", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "categories": CATEGORIES,
        "categoryLabels": CATEGORY_LABELS,
        "demoBoardCode": "7AXABR",
        "boardsCount": len(store.boards),
        "postsCount": len(store.posts),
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


@app.post("/api/posts")
def create_post(
    body: PostIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        row = store.add_post(
            teacher,
            body.boardId,
            body.title,
            body.body,
            body.category,
            body.pinned,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"post": row}


@app.delete("/api/posts/{post_id}")
def remove_post(
    post_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        store.delete_post(teacher, post_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.post("/api/posts/{post_id}/pin")
def pin_post(
    post_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        row = store.toggle_pin(teacher, post_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"post": row}


@app.get("/api/public/board/{code}")
def public_board(code: str) -> dict[str, Any]:
    view = store.public_board_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Doska kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
