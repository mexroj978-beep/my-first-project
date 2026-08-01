"""VAZIFA — maktab uy vazifalari web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import SUBJECTS, store

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="VAZIFA",
    version="1.0.0",
    description="Maktab uy vazifalarini o‘qituvchi va ota-onalar uchun bir joyda",
)


class TeacherRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class ClassIn(BaseModel):
    name: str = Field(min_length=2, max_length=60)
    school: str = Field(min_length=2, max_length=80)


class AssignmentIn(BaseModel):
    classId: str
    subject: str
    title: str = Field(min_length=2, max_length=120)
    description: str = Field(min_length=2, max_length=2000)
    dueDate: str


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
    return {"ok": True, "app": "VAZIFA", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "subjects": SUBJECTS,
        "demoClassCode": "7ADEMO",
        "classesCount": len(store.classes),
        "assignmentsCount": len(store.assignments),
    }


@app.post("/api/teachers/register")
def register_teacher(body: TeacherRegisterIn) -> dict[str, Any]:
    return store.register_teacher(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    teacher = _auth(authorization)
    return {"teacher": teacher, "classes": store.classes_for_teacher(teacher["id"])}


@app.post("/api/classes")
def create_class(
    body: ClassIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    row = store.create_class(teacher, body.name, body.school)
    return {"class": row}


@app.get("/api/classes/{class_id}/assignments")
def list_assignments(
    class_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    cls = store.classes.get(class_id)
    if not cls or cls["teacherId"] != teacher["id"]:
        raise HTTPException(status_code=404, detail="Sinf topilmadi")
    return {"assignments": store.assignments_for_class(class_id)}


@app.post("/api/assignments")
def create_assignment(
    body: AssignmentIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        row = store.create_assignment(
            teacher,
            body.classId,
            body.subject,
            body.title,
            body.description,
            body.dueDate,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"assignment": row}


@app.get("/api/public/class/{code}")
def public_class(code: str) -> dict[str, Any]:
    view = store.public_class_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Sinf kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
