"""KITOB — maktab kutubxonasi web API + UI."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .store import GENRE_LABELS, GENRES, STATUS_LABELS, STATUSES, store

STATIC = Path(__file__).parent / "static"

app = FastAPI(
    title="KITOB",
    version="1.0.0",
    description="Maktab kutubxonasi katalogini ota-onalar va kutubxonachi uchun bir joyda",
)


class LibrarianRegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=9, max_length=20)


class LibraryIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    school: str = Field(min_length=2, max_length=80)


class BookIn(BaseModel):
    libraryId: str
    title: str = Field(min_length=2, max_length=160)
    author: str = Field(min_length=2, max_length=120)
    genre: str = Field(min_length=2, max_length=20)
    status: str = Field(default="mavjud", max_length=20)
    note: str = Field(default="", max_length=300)


class StatusIn(BaseModel):
    status: str = Field(min_length=2, max_length=20)


def _auth(authorization: str | None) -> dict[str, Any]:
    token = None
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1].strip()
    librarian = store.librarian_from_token(token)
    if not librarian:
        raise HTTPException(status_code=401, detail="Avtorizatsiya kerak")
    return librarian


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"ok": True, "app": "KITOB", "version": "1.0.0"}


@app.get("/api/meta")
def meta() -> dict[str, Any]:
    return {
        "genres": GENRES,
        "genreLabels": GENRE_LABELS,
        "statuses": STATUSES,
        "statusLabels": STATUS_LABELS,
        "demoLibraryCode": "7AKITB",
        "librariesCount": len(store.libraries),
        "booksCount": len(store.books),
    }


@app.post("/api/librarians/register")
def register_librarian(body: LibrarianRegisterIn) -> dict[str, Any]:
    return store.register_librarian(body.name, body.phone)


@app.get("/api/me")
def me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    librarian = _auth(authorization)
    return store.librarian_desk(librarian)


@app.post("/api/libraries")
def create_library(
    body: LibraryIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    librarian = _auth(authorization)
    row = store.create_library(librarian, body.name, body.school)
    return {"library": row}


@app.post("/api/books")
def create_book(
    body: BookIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    librarian = _auth(authorization)
    try:
        row = store.add_book(
            librarian,
            body.libraryId,
            body.title,
            body.author,
            body.genre,
            body.status,
            body.note,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"book": row}


@app.patch("/api/books/{book_id}/status")
def patch_book_status(
    book_id: str,
    body: StatusIn,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    librarian = _auth(authorization)
    try:
        row = store.set_book_status(librarian, book_id, body.status)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"book": row}


@app.delete("/api/books/{book_id}")
def remove_book(
    book_id: str,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    librarian = _auth(authorization)
    try:
        store.delete_book(librarian, book_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True}


@app.get("/api/public/library/{code}")
def public_library(code: str) -> dict[str, Any]:
    view = store.public_library_view(code)
    if not view:
        raise HTTPException(status_code=404, detail="Kutubxona kodi topilmadi")
    return view


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
