"""KLUB — maktab to‘garaklari web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import (
    CATEGORIES,
    CATEGORY_LABELS,
    DAY_LABELS,
    DAYS,
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="KLUB",
    version="1.0.0",
    description="Maktab to‘garaklari — ota-onalar va koordinatorlar uchun",
)


class CoordinatorRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class CatalogIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    season: str = Field(default="", max_length=40)


class ClubIn(BaseModel):
    catalogId: str
    title: str = Field(min_length=2, max_length=100)
    category: str = Field(min_length=2, max_length=20)
    day: str = Field(min_length=2, max_length=20)
    meetTime: str = Field(min_length=4, max_length=5)
    room: str = Field(default="", max_length=80)
    teacher: str = Field(default="", max_length=80)
    capacity: int = Field(default=15, ge=1, le=200)
    status: str = Field(default="ochiq", max_length=20)
    note: str = Field(default="", max_length=300)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=20)


def _auth(authorization: str | None) -> dict[str, Any]:
    token = None
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1].strip()
    coordinator = store.coordinator_from_token(token)
    if not coordinator:
        raise HTTPException(status_code=401, detail="Avtorizatsiya kerak")
    return coordinator


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"ok": True, "app": "KLUB", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "categories": CATEGORIES,
        "categoryLabels": CATEGORY_LABELS,
        "days": DAYS,
        "dayLabels": DAY_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoCatalogCode": "7AKLUB",
        "catalogsCount": len(store.catalogs),
        "clubsCount": len(store.clubs),
    }


@app.post("/api/coordinators/register")
def register_coordinator(body: CoordinatorRegisterIn) -> dict[str, Any]:
    return store.register_coordinator(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    coordinator = _auth(authorization)
    return store.coordinator_desk(coordinator)


@app.post("/api/catalogs")
def create_catalog(
    body: CatalogIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    coordinator = _auth(authorization)
    try:
        row = store.create_catalog(
            coordinator,
            body.name,
            body.school,
            body.season,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"catalog": row}


@app.post("/api/clubs")
def create_club(
    body: ClubIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    coordinator = _auth(authorization)
    try:
        row = store.add_club(
            coordinator,
            body.catalogId,
            body.title,
            body.category,
            body.day,
            body.meetTime,
            body.room,
            body.teacher,
            body.capacity,
            body.status,
            body.note,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"club": row}


@app.patch("/api/clubs/{club_id}/status")
def patch_club_status(
    club_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    coordinator = _auth(authorization)
    try:
        row = store.set_club_status(coordinator, club_id, body.status)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"club": row}


@app.delete("/api/clubs/{club_id}")
def remove_club(
    club_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    coordinator = _auth(authorization)
    try:
        store.delete_club(coordinator, club_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/catalog/{code}")
def public_catalog(code: str) -> dict[str, Any]:
    view = store.public_catalog_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Katalog kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
