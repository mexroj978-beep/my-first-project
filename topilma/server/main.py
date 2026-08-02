"""TOPILMA — maktab topilmalar byurosi web API + UI."""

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
    title="TOPILMA",
    version="1.0.0",
    description="Maktab topilmalar byurosi — o‘quvchilar, ota-onalar va xodimlar uchun",
)


class StaffRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class DeskIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class ItemIn(BaseModel):
    deskId: str
    title: str = Field(min_length=2, max_length=100)
    kind: str = Field(min_length=2, max_length=20)
    foundDate: str = Field(min_length=8, max_length=12)
    place: str = Field(default="", max_length=80)
    color: str = Field(default="", max_length=40)
    status: str = Field(default="saqlanmoqda", max_length=20)
    note: str = Field(default="", max_length=300)
    contact: str = Field(default="", max_length=80)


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
    return {"ok": True, "app": "TOPILMA", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "kinds": KINDS,
        "kindLabels": KIND_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoDeskCode": "7ATOPL",
        "desksCount": len(store.desks),
        "itemsCount": len(store.items),
    }


@app.post("/api/staff/register")
def register_staff(body: StaffRegisterIn) -> dict[str, Any]:
    return store.register_staff(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    person = _auth(authorization)
    return store.staff_desk(person)


@app.post("/api/desks")
def create_desk(
    body: DeskIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.create_desk(person, body.name, body.school, body.term)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"desk": row}


@app.post("/api/items")
def create_item(
    body: ItemIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_item(
            person,
            body.deskId,
            body.title,
            body.kind,
            body.foundDate,
            body.place,
            body.color,
            body.status,
            body.note,
            body.contact,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"item": row}


@app.patch("/api/items/{item_id}/status")
def patch_item_status(
    item_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.set_item_status(person, item_id, body.status)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"item": row}


@app.delete("/api/items/{item_id}")
def remove_item(
    item_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        store.delete_item(person, item_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/desk/{code}")
def public_desk(code: str) -> dict[str, Any]:
    view = store.public_desk_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Byuro kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
