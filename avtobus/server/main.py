"""AVTOBUS — maktab avtobus marshrutlari web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import (
    DIRECTION_LABELS,
    DIRECTIONS,
    SHIFT_LABELS,
    SHIFT_TYPES,
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="AVTOBUS",
    version="1.0.0",
    description="Maktab avtobus marshrutlari — ota-onalar va dispetcherlar uchun",
)


class DispatcherRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class RouteIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    busNumber: str = Field(default="", max_length=20)
    shift: str = Field(default="ertalab", max_length=20)


class StopIn(BaseModel):
    routeId: str
    title: str = Field(min_length=2, max_length=100)
    arriveTime: str = Field(min_length=4, max_length=5)
    direction: str = Field(min_length=2, max_length=20)
    status: str = Field(default="faol", max_length=20)
    order: int = Field(default=1, ge=1, le=99)
    note: str = Field(default="", max_length=300)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=20)


def _auth(authorization: str | None) -> dict[str, Any]:
    token = None
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1].strip()
    dispatcher = store.dispatcher_from_token(token)
    if not dispatcher:
        raise HTTPException(status_code=401, detail="Avtorizatsiya kerak")
    return dispatcher


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"ok": True, "app": "AVTOBUS", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "shifts": SHIFT_TYPES,
        "shiftLabels": SHIFT_LABELS,
        "directions": DIRECTIONS,
        "directionLabels": DIRECTION_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoRouteCode": "7AAVTO",
        "routesCount": len(store.routes),
        "stopsCount": len(store.stops),
    }


@app.post("/api/dispatchers/register")
def register_dispatcher(body: DispatcherRegisterIn) -> dict[str, Any]:
    return store.register_dispatcher(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    dispatcher = _auth(authorization)
    return store.dispatcher_desk(dispatcher)


@app.post("/api/routes")
def create_route(
    body: RouteIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    dispatcher = _auth(authorization)
    try:
        row = store.create_route(
            dispatcher,
            body.name,
            body.school,
            body.busNumber,
            body.shift,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"route": row}


@app.post("/api/stops")
def create_stop(
    body: StopIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    dispatcher = _auth(authorization)
    try:
        row = store.add_stop(
            dispatcher,
            body.routeId,
            body.title,
            body.arriveTime,
            body.direction,
            body.status,
            body.order,
            body.note,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"stop": row}


@app.patch("/api/stops/{stop_id}/status")
def patch_stop_status(
    stop_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    dispatcher = _auth(authorization)
    try:
        row = store.set_stop_status(dispatcher, stop_id, body.status)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"stop": row}


@app.delete("/api/stops/{stop_id}")
def remove_stop(
    stop_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    dispatcher = _auth(authorization)
    try:
        store.delete_stop(dispatcher, stop_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/route/{code}")
def public_route(code: str) -> dict[str, Any]:
    view = store.public_route_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Marshrut kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
