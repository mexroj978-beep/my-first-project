"""OVQAT — maktab oshxona menyusi web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import MEAL_LABELS, MEAL_TYPES, store

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="OVQAT",
    version="1.0.0",
    description="Maktab oshxona menyusini ota-onalar va oshxona uchun bir joyda",
)


class ManagerRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class CanteenIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)


class MenuIn(BaseModel):
    canteenId: str
    day: str = Field(min_length=8, max_length=12)
    mealType: str = Field(min_length=2, max_length=20)
    title: str = Field(min_length=2, max_length=120)
    dishes: str = Field(min_length=2, max_length=1000)
    note: str = Field(default="", max_length=300)
    vegetarian: bool = False


def _auth(authorization: str | None) -> dict[str, Any]:
    token = None
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1].strip()
    manager = store.manager_from_token(token)
    if not manager:
        raise HTTPException(status_code=401, detail="Avtorizatsiya kerak")
    return manager


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"ok": True, "app": "OVQAT", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "mealTypes": MEAL_TYPES,
        "mealLabels": MEAL_LABELS,
        "demoCanteenCode": "7AOVQT",
        "canteensCount": len(store.canteens),
        "menusCount": len(store.menus),
    }


@app.post("/api/managers/register")
def register_manager(body: ManagerRegisterIn) -> dict[str, Any]:
    return store.register_manager(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    manager = _auth(authorization)
    return store.manager_desk(manager)


@app.post("/api/canteens")
def create_canteen(
    body: CanteenIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    manager = _auth(authorization)
    row = store.create_canteen(manager, body.name, body.school)
    return {"canteen": row}


@app.post("/api/menus")
def create_menu(
    body: MenuIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    manager = _auth(authorization)
    try:
        row = store.add_menu(
            manager,
            body.canteenId,
            body.day,
            body.mealType,
            body.title,
            body.dishes,
            body.note,
            body.vegetarian,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"menu": row}


@app.delete("/api/menus/{menu_id}")
def remove_menu(
    menu_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    manager = _auth(authorization)
    try:
        store.delete_menu(manager, menu_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/canteen/{code}")
def public_canteen(code: str) -> dict[str, Any]:
    view = store.public_canteen_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Oshxona kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
