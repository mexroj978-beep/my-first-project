"""SIFAT — maktab xizmat sifati baholash web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import (
    AREA_LABELS,
    AREAS,
    SCORE_LABELS,
    SCORES,
    STATUS_LABELS,
    STATUSES,
    store,
)

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="SIFAT",
    version="1.0.0",
    description="Maktab xizmat sifati — baholash, chora va o‘rtacha ball",
)


class StaffRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class PanelIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)
    term: str = Field(default="", max_length=40)


class ReviewIn(BaseModel):
    panelId: str
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    area: str = Field(default="oshxona", max_length=24)
    score: int = Field(default=3, ge=1, le=5)
    status: str = Field(default="yangi", max_length=24)
    authorName: str = Field(min_length=2, max_length=80)
    contact: str = Field(min_length=5, max_length=80)
    body: str = Field(min_length=5, max_length=800)


class PublicReviewIn(BaseModel):
    number: str = Field(default="", max_length=40)
    title: str = Field(min_length=2, max_length=120)
    area: str = Field(default="oshxona", max_length=24)
    score: int = Field(default=3, ge=1, le=5)
    authorName: str = Field(min_length=2, max_length=80)
    contact: str = Field(min_length=5, max_length=80)
    body: str = Field(min_length=5, max_length=800)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=24)
    action: str | None = Field(default=None, max_length=600)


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
    return {"ok": True, "app": "SIFAT", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "areas": AREAS,
        "areaLabels": AREA_LABELS,
        "scores": SCORES,
        "scoreLabels": {str(k): v for k, v in SCORE_LABELS.items()},
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoPanelCode": "7ASIFT",
        "panelsCount": len(store.panels),
        "reviewsCount": len(store.reviews),
    }


@app.post("/api/staff/register")
def register_staff(body: StaffRegisterIn) -> dict[str, Any]:
    return store.register_staff(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    person = _auth(authorization)
    return store.staff_panels(person)


@app.post("/api/panels")
def create_panel(
    body: PanelIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.create_panel(person, body.name, body.school, body.term)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"panel": row}


@app.post("/api/reviews")
def create_review(
    body: ReviewIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.add_review_staff(
            person,
            body.panelId,
            body.title,
            body.area,
            body.score,
            body.authorName,
            body.contact,
            body.body,
            body.number,
            body.status,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"review": row}


@app.patch("/api/reviews/{review_id}/status")
def patch_review_status(
    review_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        row = store.set_review_status(person, review_id, body.status, body.action)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"review": row}


@app.delete("/api/reviews/{review_id}")
def remove_review(
    review_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    person = _auth(authorization)
    try:
        store.delete_review(person, review_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/panel/{code}")
def public_panel(code: str) -> dict[str, Any]:
    view = store.public_panel_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Panel kodi topilmadi")
    return view


@app.post("/api/public/panel/{code}/reviews")
def public_submit(code: str, body: PublicReviewIn) -> dict[str, Any]:
    try:
        row = store.add_review_public(
            code,
            body.title,
            body.area,
            body.score,
            body.authorName,
            body.contact,
            body.body,
            body.number,
        )
    except ValueError as exc:
        detail = str(exc)
        status = 404 if "topilmadi" in detail.lower() else 400
        raise HTTPException(status_code=status, detail=detail) from exc
    return {"review": row}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
