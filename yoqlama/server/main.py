"""YOQLAMA — maktab yo‘qlama (davomat) web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import STATUSES, STATUS_LABELS, store

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="YOQLAMA",
    version="1.0.0",
    description="Maktab dars davomatini o‘qituvchi va ota-onalar uchun bir joyda",
)


class TeacherRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class ClassIn(BaseModel):
    name: str = Field(min_length=2, max_length=60)
    school: str = Field(min_length=2, max_length=80)


class StudentIn(BaseModel):
    classId: str
    name: str = Field(min_length=2, max_length=80)
    number: int | None = Field(default=None, ge=1, le=60)


class MarkIn(BaseModel):
    studentId: str
    status: str
    note: str = ""


class AttendanceIn(BaseModel):
    classId: str
    date: str
    marks: list[MarkIn] = Field(min_length=1)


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
    return {"ok": True, "app": "YOQLAMA", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoClassCode": "7AYQMA",
        "classesCount": len(store.classes),
        "studentsCount": len(store.students),
        "recordsCount": len(store.records),
    }


@app.post("/api/teachers/register")
def register_teacher(body: TeacherRegisterIn) -> dict[str, Any]:
    return store.register_teacher(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    teacher = _auth(authorization)
    return store.teacher_desk(teacher)


@app.post("/api/classes")
def create_class(
    body: ClassIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    row = store.create_class(teacher, body.name, body.school)
    return {"class": row}


@app.post("/api/students")
def create_student(
    body: StudentIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        row = store.add_student(teacher, body.classId, body.name, body.number)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"student": row}


@app.delete("/api/students/{student_id}")
def remove_student(
    student_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        store.delete_student(teacher, student_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.post("/api/attendance")
def save_attendance(
    body: AttendanceIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        rows = store.mark_attendance(
            teacher,
            body.classId,
            body.date,
            [m.model_dump() for m in body.marks],
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"records": rows, "count": len(rows)}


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
