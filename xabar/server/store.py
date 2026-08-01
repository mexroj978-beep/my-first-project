"""In-memory store for XABAR — maktab e'lonlari."""

from __future__ import annotations

import secrets
import uuid
from datetime import datetime, timedelta, timezone
from typing import Any


CATEGORIES = ["umumiy", "tadbir", "tatil", "muhim"]

CATEGORY_LABELS = {
    "umumiy": "Umumiy",
    "tadbir": "Tadbir",
    "tatil": "Ta'til",
    "muhim": "Muhim",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _code(n: int = 6) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(alphabet) for _ in range(n))


class Store:
    def __init__(self) -> None:
        self.teachers: dict[str, dict[str, Any]] = {}
        self.boards: dict[str, dict[str, Any]] = {}
        self.posts: dict[str, dict[str, Any]] = {}
        self.tokens: dict[str, str] = {}  # token -> teacher_id
        self._seed()

    def _seed(self) -> None:
        teacher_id = str(uuid.uuid4())
        self.teachers[teacher_id] = {
            "id": teacher_id,
            "name": "Nilufar Qodirova",
            "phone": "+998907778899",
            "createdAt": _now().isoformat(),
        }
        board_id = str(uuid.uuid4())
        self.boards[board_id] = {
            "id": board_id,
            "name": "7-A sinf e'lonlari",
            "school": "1-son maktab",
            "code": "7AXABR",
            "teacherId": teacher_id,
            "createdAt": _now().isoformat(),
        }

        samples = [
            {
                "title": "Ota-onalar yig‘ilishi",
                "body": "Juma kuni soat 17:00 da 7-A sinf ota-onalari uchun yig‘ilish. Darsxona 214.",
                "category": "tadbir",
                "pinned": True,
                "hours_ago": 5,
            },
            {
                "title": "Navbatdagi ta'til",
                "body": "Bahor ta'tili 21–25 mart kunlari. 26-martdan darslar davom etadi.",
                "category": "tatil",
                "pinned": False,
                "hours_ago": 28,
            },
            {
                "title": "Forma eslatmasi",
                "body": "Dushanbadan boshlab maktab formasi majburiy. Sport kiyimi faqat jismoniy tarbiya darsida.",
                "category": "muhim",
                "pinned": True,
                "hours_ago": 50,
            },
            {
                "title": "Kutubxona kuni",
                "body": "Chorshanba kuni kutubxonaga yangi kitoblar keldi. O‘quvchilar 14:00–15:30 oralig‘ida olishlari mumkin.",
                "category": "umumiy",
                "pinned": False,
                "hours_ago": 70,
            },
        ]
        for sample in samples:
            pid = str(uuid.uuid4())
            created = _now() - timedelta(hours=sample["hours_ago"])
            self.posts[pid] = {
                "id": pid,
                "boardId": board_id,
                "title": sample["title"],
                "body": sample["body"],
                "category": sample["category"],
                "pinned": sample["pinned"],
                "createdAt": created.isoformat(),
                "updatedAt": created.isoformat(),
            }

    def register_teacher(self, name: str, phone: str) -> dict[str, Any]:
        teacher_id = str(uuid.uuid4())
        teacher = {
            "id": teacher_id,
            "name": name.strip(),
            "phone": phone.strip(),
            "createdAt": _now().isoformat(),
        }
        self.teachers[teacher_id] = teacher
        token = secrets.token_urlsafe(24)
        self.tokens[token] = teacher_id
        return {"token": token, "teacher": teacher}

    def teacher_from_token(self, token: str | None) -> dict[str, Any] | None:
        if not token:
            return None
        tid = self.tokens.get(token)
        if not tid:
            return None
        return self.teachers.get(tid)

    def create_board(self, teacher: dict[str, Any], name: str, school: str) -> dict[str, Any]:
        board_id = str(uuid.uuid4())
        for _ in range(20):
            code = _code(6)
            if not any(b["code"] == code for b in self.boards.values()):
                break
        else:
            code = uuid.uuid4().hex[:6].upper()
        row = {
            "id": board_id,
            "name": name.strip(),
            "school": school.strip(),
            "code": code,
            "teacherId": teacher["id"],
            "createdAt": _now().isoformat(),
        }
        self.boards[board_id] = row
        return row

    def boards_for_teacher(self, teacher_id: str) -> list[dict[str, Any]]:
        return sorted(
            [b for b in self.boards.values() if b["teacherId"] == teacher_id],
            key=lambda b: b["createdAt"],
            reverse=True,
        )

    def board_by_code(self, code: str) -> dict[str, Any] | None:
        needle = code.strip().upper()
        for row in self.boards.values():
            if row["code"] == needle:
                return row
        return None

    def _sorted_posts(self, board_id: str) -> list[dict[str, Any]]:
        rows = [p for p in self.posts.values() if p["boardId"] == board_id]
        pinned = [p for p in rows if p.get("pinned")]
        unpinned = [p for p in rows if not p.get("pinned")]
        pinned.sort(key=lambda p: p["createdAt"], reverse=True)
        unpinned.sort(key=lambda p: p["createdAt"], reverse=True)
        return pinned + unpinned

    def _enrich_post(self, post: dict[str, Any]) -> dict[str, Any]:
        return {
            **post,
            "categoryLabel": CATEGORY_LABELS.get(post["category"], post["category"]),
        }

    def add_post(
        self,
        teacher: dict[str, Any],
        board_id: str,
        title: str,
        body: str,
        category: str,
        pinned: bool = False,
    ) -> dict[str, Any]:
        board = self.boards.get(board_id)
        if not board or board["teacherId"] != teacher["id"]:
            raise ValueError("Doska topilmadi yoki ruxsat yo‘q")
        clean_title = title.strip()
        clean_body = body.strip()
        cat = category.strip().lower()
        if len(clean_title) < 2:
            raise ValueError("Sarlavha juda qisqa")
        if len(clean_body) < 2:
            raise ValueError("Matn juda qisqa")
        if cat not in CATEGORIES:
            raise ValueError("Tur: umumiy / tadbir / tatil / muhim")
        if len(clean_title) > 120:
            raise ValueError("Sarlavha 120 belgidan oshmasin")
        if len(clean_body) > 2000:
            raise ValueError("Matn 2000 belgidan oshmasin")

        pid = str(uuid.uuid4())
        now = _now().isoformat()
        row = {
            "id": pid,
            "boardId": board_id,
            "title": clean_title,
            "body": clean_body,
            "category": cat,
            "pinned": bool(pinned),
            "createdAt": now,
            "updatedAt": now,
        }
        self.posts[pid] = row
        return self._enrich_post(row)

    def delete_post(self, teacher: dict[str, Any], post_id: str) -> None:
        post = self.posts.get(post_id)
        if not post:
            raise ValueError("E'lon topilmadi")
        board = self.boards.get(post["boardId"])
        if not board or board["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        del self.posts[post_id]

    def toggle_pin(self, teacher: dict[str, Any], post_id: str) -> dict[str, Any]:
        post = self.posts.get(post_id)
        if not post:
            raise ValueError("E'lon topilmadi")
        board = self.boards.get(post["boardId"])
        if not board or board["teacherId"] != teacher["id"]:
            raise ValueError("Ruxsat yo‘q")
        post["pinned"] = not bool(post.get("pinned"))
        post["updatedAt"] = _now().isoformat()
        return self._enrich_post(post)

    def _category_counts(self, posts: list[dict[str, Any]]) -> dict[str, int]:
        counts = {c: 0 for c in CATEGORIES}
        for post in posts:
            counts[post["category"]] = counts.get(post["category"], 0) + 1
        return counts

    def public_board_view(self, code: str) -> dict[str, Any] | None:
        board = self.board_by_code(code)
        if not board:
            return None
        teacher = self.teachers.get(board.get("teacherId", ""), {})
        posts = [self._enrich_post(p) for p in self._sorted_posts(board["id"])]
        return {
            "board": {
                "id": board["id"],
                "name": board["name"],
                "school": board["school"],
                "code": board["code"],
                "teacherName": teacher.get("name", ""),
            },
            "posts": posts,
            "postsCount": len(posts),
            "pinnedCount": sum(1 for p in posts if p.get("pinned")),
            "categories": CATEGORIES,
            "categoryLabels": CATEGORY_LABELS,
            "categoryCounts": self._category_counts(posts),
        }

    def teacher_desk(self, teacher: dict[str, Any]) -> dict[str, Any]:
        boards = self.boards_for_teacher(teacher["id"])
        board_payload = []
        for board in boards:
            posts = [self._enrich_post(p) for p in self._sorted_posts(board["id"])]
            board_payload.append(
                {
                    **board,
                    "posts": posts,
                    "postsCount": len(posts),
                    "pinnedCount": sum(1 for p in posts if p.get("pinned")),
                    "categoryCounts": self._category_counts(posts),
                }
            )
        return {
            "teacher": teacher,
            "boards": board_payload,
            "categories": CATEGORIES,
            "categoryLabels": CATEGORY_LABELS,
        }


store = Store()
