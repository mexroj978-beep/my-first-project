"""KITOB API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from kitob.server.main import app
from kitob.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.librarians = fresh.librarians
    store.libraries = fresh.libraries
    store.books = fresh.books
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "KITOB"


def test_meta_and_demo_library() -> None:
    meta = client.get("/api/meta").json()
    assert "badiiy" in meta["genres"]
    assert meta["demoLibraryCode"] == "7AKITB"

    pub = client.get("/api/public/library/7AKITB")
    assert pub.status_code == 200
    body = pub.json()
    assert body["library"]["name"] == "1-son maktab kutubxonasi"
    assert body["booksCount"] >= 1
    assert body["availableCount"] >= 1
    assert any(b["isAvailable"] for b in body["books"])


def test_librarian_flow_library_and_books() -> None:
    reg = client.post(
        "/api/librarians/register",
        json={"name": "Aziza", "phone": "+998901234567"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/libraries",
        headers=headers,
        json={"name": "5-son kutubxona", "school": "5-son maktab"},
    )
    assert created.status_code == 200
    library_id = created.json()["library"]["id"]
    library_code = created.json()["library"]["code"]

    book = client.post(
        "/api/books",
        headers=headers,
        json={
            "libraryId": library_id,
            "title": "Alpomish",
            "author": "Xalq dostoni",
            "genre": "badiiy",
            "status": "mavjud",
            "note": "Epik doston",
        },
    )
    assert book.status_code == 200
    book_id = book.json()["book"]["id"]
    assert book.json()["book"]["genreLabel"] == "Badiiy"
    assert book.json()["book"]["isAvailable"] is True

    # Duplicate title+author rejected
    dup = client.post(
        "/api/books",
        headers=headers,
        json={
            "libraryId": library_id,
            "title": "Alpomish",
            "author": "Xalq dostoni",
            "genre": "badiiy",
        },
    )
    assert dup.status_code == 400

    # Invalid genre
    bad = client.post(
        "/api/books",
        headers=headers,
        json={
            "libraryId": library_id,
            "title": "Noma’lum",
            "author": "Muallif",
            "genre": "fantastika",
        },
    )
    assert bad.status_code == 400

    toggled = client.patch(
        f"/api/books/{book_id}/status",
        headers=headers,
        json={"status": "band"},
    )
    assert toggled.status_code == 200
    assert toggled.json()["book"]["status"] == "band"
    assert toggled.json()["book"]["isAvailable"] is False

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    desk = me.json()
    assert desk["librarian"]["name"] == "Aziza"
    assert desk["libraries"][0]["booksCount"] == 1
    assert desk["libraries"][0]["borrowedCount"] == 1

    pub = client.get(f"/api/public/library/{library_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["library"]["librarianName"] == "Aziza"
    assert body["statusCounts"]["band"] == 1
    assert body["books"][0]["title"] == "Alpomish"

    deleted = client.delete(f"/api/books/{book_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/library/{library_code}")
    assert pub2.json()["booksCount"] == 0


def test_public_library_not_found() -> None:
    res = client.get("/api/public/library/XXXXXX")
    assert res.status_code == 404


def test_books_require_auth() -> None:
    res = client.post(
        "/api/books",
        json={
            "libraryId": "x",
            "title": "Test",
            "author": "Muallif",
            "genre": "badiiy",
        },
    )
    assert res.status_code == 401
