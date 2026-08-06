"""MUROJAAT — maktab murojaat portali web API + UI."""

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
    PRIORITIES,
    PRIORITY_LABELS,
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="MUROJAAT",
    version="1.0.0",
    description="Maktab murojaatlari — yuborish, javob va kuzatish",
)


class StaffRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class PortalIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class TicketIn(BaseModel):
    portalId: str
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    kind: str = Field(default="shikoyat", max_length=24)
    priority: str = Field(default="oddiy", max_length=24)
    status: str = Field(default="yangi", max_length=24)
    authorName: str = Field(min_length=2, max_length=80)
    contact: str = Field(min_length=5, max_length=80)
    body: str = Field(min_length=5, max_length=800)


class PublicTicketIn(BaseModel):
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    kind: str = Field(default="shikoyat", max_length=24)
    priority: str = Field(default="oddiy", max_length=24)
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
    person = store.staff_from_token(token)
    if not person:
        raise HTTPException(status_code=401, detail="Avtorizatsiya kerak")
    return person


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"ok": True, "app": "MUROJAAT", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "kinds": KINDS,
        "kindLabels": KIND_LABELS,
        "priorities": PRIORITIES,
        "priorityLabels": PRIORITY_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoPortalCode": "7AMRJT",
        "portalsCount": len(store.portals),
        "ticketsCount": len(store.tickets),
    }


@app.post("/api/staff/register")
def register_staff(body: StaffRegisterIn) -> dict[str, Any]:
    return store.register_staff(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    person = _auth(authorization)
    return store.staff_portals(person)


@app.post("/api/portals")
def create_portal(
    body: PortalIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.create_portal(person, body.name, body.school, body.term)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"portal": row}


@app.post("/api/tickets")
def create_ticket(
    body: TicketIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_ticket_staff(
            person,
            body.portalId,
            body.title,
            body.kind,
            body.priority,
            body.authorName,
            body.contact,
            body.body,
            body.number,
            body.status,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ticket": row}


@app.patch("/api/tickets/{ticket_id}/status")
def patch_ticket_status(
    ticket_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.set_ticket_status(person, ticket_id, body.status, body.reply)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ticket": row}


@app.delete("/api/tickets/{ticket_id}")
def remove_ticket(
    ticket_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        store.delete_ticket(person, ticket_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/portal/{code}")
def public_portal(code: str) -> dict[str, Any]:
    view = store.public_portal_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Portal kodi topilmadi")
    return view


@app.post("/api/public/portal/{code}/tickets")
def public_submit(code: str, body: PublicTicketIn) -> dict[str, Any]:
    try:
        row = store.add_ticket_public(
            code,
            body.title,
            body.kind,
            body.priority,
            body.authorName,
            body.contact,
            body.body,
            body.number,
        )
    except ValueError as exc:
        detail = str(exc)
        status = 404 if "topilmadi" in detail.lower() else 400
        raise HTTPException(status_code=status, detail=detail) from exc
    return {"ticket": row}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
