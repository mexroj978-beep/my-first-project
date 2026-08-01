"""BAHO — elektron jurnal web API + UI."""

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
    title="BAHO",
    version="1.0.0",
    description="Maktab baholarini o‘qituvchi va ota-onalar uchun bir joyda",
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
    code: str | None = Field(default=None, max_length=12)


class GradeIn(BaseModel):
    studentId: str
    subject: str
    score: int = Field(ge=2, le=5)
    note: str = Field(default="", max_length=200)
    date: str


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
    return {"ok": True, "app": "BAHO", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "subjects": SUBJECTS,
        "demoStudentCode": "ALI7A",
        "demoClassCode": "7ABAHO",
        "classesCount": len(store.classes),
        "studentsCount": len(store.students),
        "gradesCount": len(store.grades),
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
        row = store.add_student(teacher, body.classId, body.name, body.code)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"student": row}


@app.post("/api/grades")
def create_grade(
    body: GradeIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    teacher = _auth(authorization)
    try:
        row = store.add_grade(
            teacher,
            body.studentId,
            body.subject,
            body.score,
            body.note,
            body.date,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"grade": row}


@app.get("/api/public/student/{code}")
def public_student(code: str) -> dict[str, Any]:
    view = store.public_student_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="O‘quvchi kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
