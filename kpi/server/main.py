"""KPI — maktab xizmat KPI paneli web API + UI."""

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
    DOMAIN_LABELS,
    DOMAINS,
    RAG_LABELS,
    RAGS,
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="KPI",
    version="1.0.0",
    description="Maktab xizmat KPI — maqsad, haqiqiy qiymat va RAG holat",
)


class CoordinatorRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class BoardIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class KpiIn(BaseModel):
    boardId: str
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    domain: str = Field(default="davomat", max_length=24)
    direction: str = Field(default="yuqori_yaxshi", max_length=24)
    unit: str = Field(default="%", max_length=24)
    target: float = Field(default=100, ge=0, le=1_000_000_000)
    actual: float = Field(default=0, ge=0, le=1_000_000_000)
    period: str = Field(min_length=2, max_length=40)
    status: str = Field(default="yangi", max_length=24)
    ownerName: str = Field(min_length=2, max_length=80)
    contact: str = Field(min_length=5, max_length=80)
    note: str = Field(min_length=5, max_length=800)


class PublicKpiIn(BaseModel):
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    domain: str = Field(default="davomat", max_length=24)
    direction: str = Field(default="yuqori_yaxshi", max_length=24)
    unit: str = Field(default="%", max_length=24)
    target: float = Field(default=100, ge=0, le=1_000_000_000)
    actual: float = Field(default=0, ge=0, le=1_000_000_000)
    period: str = Field(min_length=2, max_length=40)
    ownerName: str = Field(min_length=2, max_length=80)
    contact: str = Field(min_length=5, max_length=80)
    note: str = Field(min_length=5, max_length=800)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=24)
    action: str | None = Field(default=None, max_length=600)
    actual: float | None = Field(default=None, ge=0, le=1_000_000_000)


def _auth(authorization: str | None) -> dict[str, Any]:
    token = None
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1].strip()
    person = store.coordinator_from_token(token)
    if not person:
        raise HTTPException(status_code=401, detail="Avtorizatsiya kerak")
    return person


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"ok": True, "app": "KPI", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "domains": DOMAINS,
        "domainLabels": DOMAIN_LABELS,
        "directions": DIRECTIONS,
        "directionLabels": DIRECTION_LABELS,
        "rags": RAGS,
        "ragLabels": RAG_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoBoardCode": "7AKPI",
        "boardsCount": len(store.boards),
        "kpisCount": len(store.kpis),
    }


@app.post("/api/coordinators/register")
def register_coordinator(body: CoordinatorRegisterIn) -> dict[str, Any]:
    return store.register_coordinator(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    person = _auth(authorization)
    return store.coordinator_boards(person)


@app.post("/api/boards")
def create_board(
    body: BoardIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.create_board(person, body.name, body.school, body.term)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"board": row}


@app.post("/api/kpis")
def create_kpi(
    body: KpiIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_kpi_coordinator(
            person,
            body.boardId,
            body.title,
            body.domain,
            body.direction,
            body.unit,
            body.target,
            body.actual,
            body.period,
            body.ownerName,
            body.contact,
            body.note,
            body.number,
            body.status,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"kpi": row}


@app.patch("/api/kpis/{kpi_id}/status")
def patch_kpi_status(
    kpi_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.set_kpi_status(
            person, kpi_id, body.status, body.action, body.actual
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"kpi": row}


@app.delete("/api/kpis/{kpi_id}")
def remove_kpi(
    kpi_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        store.delete_kpi(person, kpi_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/board/{code}")
def public_board(code: str) -> dict[str, Any]:
    view = store.public_board_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Panel kodi topilmadi")
    return view


@app.post("/api/public/board/{code}/kpis")
def public_submit(code: str, body: PublicKpiIn) -> dict[str, Any]:
    try:
        row = store.add_kpi_public(
            code,
            body.title,
            body.domain,
            body.direction,
            body.unit,
            body.target,
            body.actual,
            body.period,
            body.ownerName,
            body.contact,
            body.note,
            body.number,
        )
    except ValueError as exc:
        detail = str(exc)
        status = 404 if "topilmadi" in detail.lower() else 400
        raise HTTPException(status_code=status, detail=detail) from exc
    return {"kpi": row}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
