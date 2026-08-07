"""DAFTAR — elektron sinf daftari web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import (
    HOUR_LABELS,
    HOURS,
    MARK_KIND_LABELS,
    MARK_KINDS,
    STATUS_LABELS,
    STATUSES,
    SUBJECT_LABELS,
    SUBJECTS,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="DAFTAR",
    version="1.0.0",
    description="Elektron sinf daftari — fan, baho turi va o‘quvchi baholari",
)


class TeacherRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class DaftarIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    className: str = Field(default="", max_length=40)
    term: str = Field(default="", max_length=40)


class EntryIn(BaseModel):
    daftarId: str
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    subject: str = Field(default="boshqa", max_length=24)
    markKind: str = Field(default="joriy", max_length=24)
    hour: str = Field(default="1", max_length=8)
    date: str = Field(default="", max_length=40)
    student: str = Field(min_length=2, max_length=80)
    className: str = Field(min_length=1, max_length=40)
    teacher: str = Field(min_length=2, max_length=80)
    grade: int | None = Field(default=None, ge=1, le=5)
    status: str = Field(default="yozildi", max_length=24)
    contact: str = Field(min_length=5, max_length=80)
    notes: str = Field(min_length=5, max_length=800)


class PublicEntryIn(BaseModel):
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    subject: str = Field(default="boshqa", max_length=24)
    markKind: str = Field(default="joriy", max_length=24)
    hour: str = Field(default="1", max_length=8)
    date: str = Field(default="", max_length=40)
    student: str = Field(min_length=2, max_length=80)
    className: str = Field(min_length=1, max_length=40)
    teacher: str = Field(min_length=2, max_length=80)
    grade: int | None = Field(default=None, ge=1, le=5)
    contact: str = Field(min_length=5, max_length=80)
    notes: str = Field(min_length=5, max_length=800)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=24)
    grade: int | None = Field(default=None, ge=1, le=5)
    notes: str | None = Field(default=None, max_length=800)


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
    return {"ok": True, "app": "DAFTAR", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "subjects": SUBJECTS,
        "subjectLabels": SUBJECT_LABELS,
        "markKinds": MARK_KINDS,
        "markKindLabels": MARK_KIND_LABELS,
        "hours": HOURS,
        "hourLabels": HOUR_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "gradeMin": 1,
        "gradeMax": 5,
        "demoDaftarCode": "7ADAFT",
        "daftarsCount": len(store.daftars),
        "recordsCount": len(store.entries),
    }


@app.post("/api/teachers/register")
def register_teacher(body: TeacherRegisterIn) -> dict[str, Any]:
    return store.register_teacher(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    person = _auth(authorization)
    return store.teacher_daftars(person)


@app.post("/api/daftars")
def create_daftar(
    body: DaftarIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.create_daftar(
            person, body.name, body.school, body.className, body.term
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"daftar": row}


@app.post("/api/entries")
def create_entry(
    body: EntryIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_entry_teacher(
            person,
            body.daftarId,
            body.title,
            body.subject,
            body.markKind,
            body.hour,
            body.date,
            body.student,
            body.className,
            body.teacher,
            body.grade,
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
            body.grade,
            body.notes,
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


@app.get("/api/public/daftar/{code}")
def public_daftar(code: str) -> dict[str, Any]:
    view = store.public_daftar_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Daftar kodi topilmadi")
    return view


@app.post("/api/public/daftar/{code}/entries")
def public_submit(code: str, body: PublicEntryIn) -> dict[str, Any]:
    try:
        row = store.add_entry_public(
            code,
            body.title,
            body.subject,
            body.markKind,
            body.hour,
            body.date,
            body.student,
            body.className,
            body.teacher,
            body.grade,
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
