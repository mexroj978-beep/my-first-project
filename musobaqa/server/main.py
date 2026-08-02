"""MUSOBAQA — maktab musobaqalari web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import (
    LEVEL_LABELS,
    LEVELS,
    STATUS_LABELS,
    STATUSES,
    SUBJECT_LABELS,
    SUBJECTS,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="MUSOBAQA",
    version="1.0.0",
    description="Maktab musobaqalari — olimpiada va tanlovlar jurnali",
)


class StaffRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class OfficeIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class EntryIn(BaseModel):
    officeId: str
    title: str = Field(min_length=2, max_length=120)
    studentName: str = Field(min_length=2, max_length=80)
    className: str = Field(min_length=1, max_length=20)
    contestDate: str = Field(min_length=8, max_length=12)
    contestTime: str = Field(default="", max_length=8)
    subject: str = Field(default="matematika", max_length=20)
    level: str = Field(default="maktab", max_length=20)
    status: str = Field(default="rejalashtirilgan", max_length=20)
    place: str = Field(default="", max_length=120)
    result: str = Field(default="", max_length=80)
    detail: str = Field(default="", max_length=300)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=20)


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
    return {"ok": True, "app": "MUSOBAQA", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "subjects": SUBJECTS,
        "subjectLabels": SUBJECT_LABELS,
        "levels": LEVELS,
        "levelLabels": LEVEL_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoOfficeCode": "7AMSBQ",
        "officesCount": len(store.offices),
        "entriesCount": len(store.entries),
    }


@app.post("/api/staff/register")
def register_staff(body: StaffRegisterIn) -> dict[str, Any]:
    return store.register_staff(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    person = _auth(authorization)
    return store.staff_office(person)


@app.post("/api/offices")
def create_office(
    body: OfficeIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.create_office(person, body.name, body.school, body.term)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"office": row}


@app.post("/api/entries")
def create_entry(
    body: EntryIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_entry(
            person,
            body.officeId,
            body.title,
            body.studentName,
            body.className,
            body.contestDate,
            body.contestTime,
            body.subject,
            body.level,
            body.status,
            body.place,
            body.result,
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


@app.get("/api/public/office/{code}")
def public_office(code: str) -> dict[str, Any]:
    view = store.public_office_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Markaz kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
