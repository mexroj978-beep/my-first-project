"""AUDIT — maktab ichki auditi web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import (
    DOMAIN_LABELS,
    DOMAINS,
    SEVERITIES,
    SEVERITY_LABELS,
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="AUDIT",
    version="1.0.0",
    description="Maktab ichki auditi — topilma, og‘irlik va bartaraf etish",
)


class AuditorRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class BoardIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class FindingIn(BaseModel):
    boardId: str
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    domain: str = Field(default="hujjat", max_length=24)
    severity: str = Field(default="oddiy", max_length=24)
    status: str = Field(default="yangi", max_length=24)
    authorName: str = Field(min_length=2, max_length=80)
    contact: str = Field(min_length=5, max_length=80)
    body: str = Field(min_length=5, max_length=800)


class PublicFindingIn(BaseModel):
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    domain: str = Field(default="hujjat", max_length=24)
    severity: str = Field(default="oddiy", max_length=24)
    authorName: str = Field(min_length=2, max_length=80)
    contact: str = Field(min_length=5, max_length=80)
    body: str = Field(min_length=5, max_length=800)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=24)
    remedy: str | None = Field(default=None, max_length=600)


def _auth(authorization: str | None) -> dict[str, Any]:
    token = None
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1].strip()
    person = store.auditor_from_token(token)
    if not person:
        raise HTTPException(status_code=401, detail="Avtorizatsiya kerak")
    return person


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"ok": True, "app": "AUDIT", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "domains": DOMAINS,
        "domainLabels": DOMAIN_LABELS,
        "severities": SEVERITIES,
        "severityLabels": SEVERITY_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoBoardCode": "7AUDIT",
        "boardsCount": len(store.boards),
        "findingsCount": len(store.findings),
    }


@app.post("/api/auditors/register")
def register_auditor(body: AuditorRegisterIn) -> dict[str, Any]:
    return store.register_auditor(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    person = _auth(authorization)
    return store.auditor_boards(person)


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


@app.post("/api/findings")
def create_finding(
    body: FindingIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_finding_auditor(
            person,
            body.boardId,
            body.title,
            body.domain,
            body.severity,
            body.authorName,
            body.contact,
            body.body,
            body.number,
            body.status,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"finding": row}


@app.patch("/api/findings/{finding_id}/status")
def patch_finding_status(
    finding_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.set_finding_status(person, finding_id, body.status, body.remedy)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"finding": row}


@app.delete("/api/findings/{finding_id}")
def remove_finding(
    finding_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        store.delete_finding(person, finding_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/board/{code}")
def public_board(code: str) -> dict[str, Any]:
    view = store.public_board_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Panel kodi topilmadi")
    return view


@app.post("/api/public/board/{code}/findings")
def public_submit(code: str, body: PublicFindingIn) -> dict[str, Any]:
    try:
        row = store.add_finding_public(
            code,
            body.title,
            body.domain,
            body.severity,
            body.authorName,
            body.contact,
            body.body,
            body.number,
        )
    except ValueError as exc:
        detail = str(exc)
        status = 404 if "topilmadi" in detail.lower() else 400
        raise HTTPException(status_code=status, detail=detail) from exc
    return {"finding": row}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
