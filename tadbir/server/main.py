"""TADBIR — maktab tadbirlari web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import STATUS_LABELS, STATUSES, TYPE_LABELS, EVENT_TYPES, store

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="TADBIR",
    version="1.0.0",
    description="Maktab tadbirlarini ota-onalar va tashkilotchilar uchun bir joyda",
)


class OrganizerRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class CalendarIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)


class EventIn(BaseModel):
    calendarId: str
    title: str = Field(min_length=2, max_length=100)
    eventDate: str = Field(min_length=8, max_length=12)
    eventType: str = Field(min_length=2, max_length=20)
    status: str = Field(default="rejalashtirilgan", max_length=30)
    place: str = Field(default="", max_length=80)
    audience: str = Field(default="", max_length=80)
    note: str = Field(default="", max_length=300)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=30)


def _auth(authorization: str | None) -> dict[str, Any]:
    token = None
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1].strip()
    organizer = store.organizer_from_token(token)
    if not organizer:
        raise HTTPException(status_code=401, detail="Avtorizatsiya kerak")
    return organizer


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"ok": True, "app": "TADBIR", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "types": EVENT_TYPES,
        "typeLabels": TYPE_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoCalendarCode": "7ATDBR",
        "calendarsCount": len(store.calendars),
        "eventsCount": len(store.events),
    }


@app.post("/api/organizers/register")
def register_organizer(body: OrganizerRegisterIn) -> dict[str, Any]:
    return store.register_organizer(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    organizer = _auth(authorization)
    return store.organizer_desk(organizer)


@app.post("/api/calendars")
def create_calendar(
    body: CalendarIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    organizer = _auth(authorization)
    row = store.create_calendar(organizer, body.name, body.school)
    return {"calendar": row}


@app.post("/api/events")
def create_event(
    body: EventIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    organizer = _auth(authorization)
    try:
        row = store.add_event(
            organizer,
            body.calendarId,
            body.title,
            body.eventDate,
            body.eventType,
            body.status,
            body.place,
            body.audience,
            body.note,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"event": row}


@app.patch("/api/events/{event_id}/status")
def patch_event_status(
    event_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    organizer = _auth(authorization)
    try:
        row = store.set_event_status(organizer, event_id, body.status)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"event": row}


@app.delete("/api/events/{event_id}")
def remove_event(
    event_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    organizer = _auth(authorization)
    try:
        store.delete_event(organizer, event_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/calendar/{code}")
def public_calendar(code: str) -> dict[str, Any]:
    view = store.public_calendar_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Tadbirlar taqvimi kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
