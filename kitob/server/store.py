"""In-memory store for KITOB — maktab kutubxonasi."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timezone
from typing import Any


GENRES = ["badiiy", "darslik", "ilmiy", "bolalar"]

GENRE_LABELS = {
    "badiiy": "Badiiy",
    "darslik": "Darslik",
    "ilmiy": "Ilmiy",
    "bolalar": "Bolalar",
}

STATUSES = ["mavjud", "band"]

STATUS_LABELS = {
    "mavjud": "Mavjud",
    "band": "Band",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


class Store:
    def __init__(self) -> None:
        self.librarians: dict[str, dict[str, Any]] = {}
        self.libraries: dict[str, dict[str, Any]] = {}
        self.books: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> librarian_id
        self._seed()

    def _seed(self) -> None:
        librarian_id = str(uuid.uuid4())
        self.librarians[librarian_id] = {
            "id": librarian_id,
            "name": "Malika Yusupova",
            "phone": "+998901112244",
            "createdAt": _now().isoformat(),
        }
        library_id = str(uuid.uuid4())
        self.libraries[library_id] = {
            "id": library_id,
            "name": "1-son maktab kutubxonasi",
            "school": "1-son maktab",
            "code": "7AKITB",
            "librarianId": librarian_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "title": "O‘tkan kunlar",
                "author": "Abdulla Qodiriy",
                "genre": "badiiy",
                "status": "mavjud",
                "note": "Klassika, 2 nusxa",
            },
            {
                "title": "Algebra 7-sinf",
                "author": "T. N. Abdullayev",
                "genre": "darslik",
                "status": "band",
                "note": "7-A sinfiga berilgan",
            },
            {
                "title": "Yulduzlar osmoni",
                "author": "Astronomiya to‘plami",
                "genre": "ilmiy",
                "status": "mavjud",
                "note": "Sinfdan tashqari o‘qish",
            },
            {
                "title": "Zumrad va Qimmat",
                "author": "Xalq ertagi",
                "genre": "bolalar",
                "status": "mavjud",
                "note": "Boshlang‘ich sinflar",
            },
            {
                "title": "Kichkina shahzoda",
                "author": "Antoine de Saint-Exupéry",
                "genre": "bolalar",
                "status": "band",
                "note": "Tarjima: o‘zbek",
            },
        ]
        for sample in samples:
            bid = str(uuid.uuid4())
            created = _now()
            self.books[bid] = {
                "id": bid,
                "libraryId": library_id,
                "title": sample["title"],
                "author": sample["author"],
                "genre": sample["genre"],
                "status": sample["status"],
                "note": sample["note"],
                "createdAt": created.isoformat(),
                "updatedAt": created.isoformat(),
            }

    def register_librarian(self, name: str, phone: str) -> dict[str, Any]:
        librarian_id = str(uuid.uuid4())
        librarian = {
            "id": librarian_id,
            "name": name.strip(),
            "phone": phone.strip(),
            "createdAt": _now().isoformat(),
        }
        self.librarians[librarian_id] = librarian
        token = secrets.token_urlsafe(24)
        self.tokens[token] = librarian_id
        return {"token": token, "librarian": librarian}

    def librarian_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        lid = self.tokens.get(token)
        if not lid:
            return None
        return self.librarians.get(lid)

    def create_library(self, librarian: dict[str, Any], name: str, school: str) -> dict[str, Any]:
        library_id = str(uuid.uuid4())
        for _ in range(20):
            code = _code(6)
            if not any(lib["code"] == code for lib in self.libraries.values()):
                break
        else:
            code = uuid.uuid4().hex[:6].upper()
        row = {
            "id": library_id,
            "name": name.strip(),
            "school": school.strip(),
            "code": code,
            "librarianId": librarian["id"],
            "createdAt": _now().isoformat(),
        }
        self.libraries[library_id] = row
        return row

    def libraries_for_librarian(self, librarian_id: str) -> list[dict[str, Any]]:
        return sorted(
            [lib for lib in self.libraries.values() if lib["librarianId"] == librarian_id],
            key=lambda lib: lib["createdAt"],
            reverse=True,
        )

    def library_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.libraries.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_books(self, library_id: str) -> list[dict[str, Any]]:
        rows = [b for b in self.books.values() if b["libraryId"] == library_id]
        rows.sort(
            key=lambda b: (
                0 if b["status"] == "mavjud" else 1,
                b["title"].lower(),
                b["createdAt"],
            )
        )
        return rows

    def _enrich_book(self, book: dict[str, Any]) -> dict[str, Any]:
        return {
            **book,
            "genreLabel": GENRE_LABELS.get(book["genre"], book["genre"]),
            "statusLabel": STATUS_LABELS.get(book["status"], book["status"]),
            "isAvailable": book["status"] == "mavjud",
        }

    def add_book(
        self,
        librarian: dict[str, Any],
        library_id: str,
        title: str,
        author: str,
        genre: str,
        status: str = "mavjud",
        note: str = "",
    ) -> dict[str, Any]:
        library = self.libraries.get(library_id)
        if not library or library["librarianId"] != librarian["id"]:
            raise ValueError("Kutubxona topilmadi yoki ruxsat yo‘q")

        clean_title = title.strip()
        clean_author = author.strip()
        clean_note = (note or "").strip()
        clean_genre = genre.strip().lower()
        clean_status = status.strip().lower()

        if len(clean_title) < 2:
            raise ValueError("Kitob nomi juda qisqa")
        if len(clean_author) < 2:
            raise ValueError("Muallif nomi juda qisqa")
        if clean_genre not in GENRES:
            raise ValueError("Janr: badiiy / darslik / ilmiy / bolalar")
        if clean_status not in STATUSES:
            raise ValueError("Holat: mavjud / band")
        if len(clean_title) > 160:
            raise ValueError("Kitob nomi 160 belgidan oshmasin")
        if len(clean_author) > 120:
            raise ValueError("Muallif 120 belgidan oshmasin")
        if len(clean_note) > 300:
            raise ValueError("Izoh 300 belgidan oshmasin")

        for existing in self.books.values():
            if (
                existing["libraryId"] == library_id
                and existing["title"].lower() == clean_title.lower()
                and existing["author"].lower() == clean_author.lower()
            ):
                raise ValueError("Shu kitob allaqachon katalogda bor")

        bid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": bid,
            "libraryId": library_id,
            "title": clean_title,
            "author": clean_author,
            "genre": clean_genre,
            "status": clean_status,
            "note": clean_note,
            "createdAt": now,
            "updatedAt": now,
        }
        self.books[bid] = row
        return self._enrich_book(row)

    def set_book_status(
        self,
        librarian: dict[str, Any],
        book_id: str,
        status: str,
    ) -> dict[str, Any]:
        book = self.books.get(book_id)
        if not book:
            raise ValueError("Kitob topilmadi")
        library = self.libraries.get(book["libraryId"])
        if not library or library["librarianId"] != librarian["id"]:
            raise ValueError("Ruxsat yo‘q")
        clean_status = status.strip().lower()
        if clean_status not in STATUSES:
            raise ValueError("Holat: mavjud / band")
        book["status"] = clean_status
        book["updatedAt"] = _now().isoformat()
        return self._enrich_book(book)

    def delete_book(self, librarian: dict[str, Any], book_id: str) -> None:
        book = self.books.get(book_id)
        if not book:
            raise ValueError("Kitob topilmadi")
        library = self.libraries.get(book["libraryId"])
        if not library or library["librarianId"] != librarian["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.books[book_id]

    def _genre_counts(self, books: list[dict[str, Any]]) -> dict[str, int]:
        counts = {g: 0 for g in GENRES}
        for book in books:
            counts[book["genre"]] = counts.get(book["genre"], 0) + 1
        return counts

    def _status_counts(self, books: list[dict[str, Any]]) -> dict[str, int]:
        counts = {s: 0 for s in STATUSES}
        for book in books:
            counts[book["status"]] = counts.get(book["status"], 0) + 1
        return counts

    def public_library_view(self, code: str) -> dict[str, Any] | None:
        library = self.library_by_code(code)
        if not library:
            return None
        librarian = self.librarians.get(library.get("librarianId", ""), {})
        books = [self._enrich_book(b) for b in self._sorted_books(library["id"])]
        available = sum(1 for b in books if b["isAvailable"])
        return {
            "library": {
                "id": library["id"],
                "name": library["name"],
                "school": library["school"],
                "code": library["code"],
                "librarianName": librarian.get("name", ""),
            },
            "books": books,
            "booksCount": len(books),
            "availableCount": available,
            "borrowedCount": len(books) - available,
            "genres": GENRES,
            "genreLabels": GENRE_LABELS,
            "genreCounts": self._genre_counts(books),
            "statusCounts": self._status_counts(books),
        }

    def librarian_desk(self, librarian: dict[str, Any]) -> dict[str, Any]:
        libraries = self.libraries_for_librarian(librarian["id"])
        payload = []
        for library in libraries:
            books = [self._enrich_book(b) for b in self._sorted_books(library["id"])]
            available = sum(1 for b in books if b["isAvailable"])
            payload.append(
                {
                    **library,
                    "books": books,
                    "booksCount": len(books),
                    "availableCount": available,
                    "borrowedCount": len(books) - available,
                    "genreCounts": self._genre_counts(books),
                    "statusCounts": self._status_counts(books),
                }
            )
        return {
            "librarian": librarian,
            "libraries": payload,
            "genres": GENRES,
            "genreLabels": GENRE_LABELS,
            "statuses": STATUSES,
            "statusLabels": STATUS_LABELS,
        }


store = Store()
