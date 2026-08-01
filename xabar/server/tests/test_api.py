"""XABAR API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from xabar.server.main import app
from xabar.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.teachers = fresh.teachers
    store.boards = fresh.boards
    store.posts = fresh.posts
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "XABAR"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "umumiy" in meta["categories"]
    assert meta["demoBoardCode"] == "7AXABR"

    pub = client.get("/api/public/board/7AXABR")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["name"] == "7-A sinf e'lonlari"
    assert body["postsCount"] >= 1
    assert body["pinnedCount"] >= 1
    assert any(p["pinned"] for p in body["posts"])


def test_teacher_flow_board_and_posts() -> None:
    reg = client.post(
        "/api/teachers/register",
        json={"name": "Aziza", "phone": "+998901234567"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/boards",
        headers=headers,
        json={"name": "8-B e'lonlari", "school": "5-son maktab"},
    )
    assert created.status_code == 200
    board_id = created.json()["board"]["id"]
    board_code = created.json()["board"]["code"]

    post = client.post(
        "/api/posts",
        headers=headers,
        json={
            "boardId": board_id,
            "title": "Sport kuni",
            "body": "Shanba kuni stadionda yugurish musobaqasi.",
            "category": "tadbir",
            "pinned": True,
        },
    )
    assert post.status_code == 200
    post_id = post.json()["post"]["id"]
    assert post.json()["post"]["categoryLabel"] == "Tadbir"
    assert post.json()["post"]["pinned"] is True

    # Invalid category
    bad = client.post(
        "/api/posts",
        headers=headers,
        json={
            "boardId": board_id,
            "title": "Xato",
            "body": "Noto‘g‘ri tur",
            "category": "boshqa",
        },
    )
    assert bad.status_code == 400

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    desk = me.json()
    assert desk["teacher"]["name"] == "Aziza"
    assert desk["boards"][0]["postsCount"] == 1

    pub = client.get(f"/api/public/board/{board_code}")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["teacherName"] == "Aziza"
    assert body["categoryCounts"]["tadbir"] == 1
    assert body["posts"][0]["title"] == "Sport kuni"

    # Unpin
    pin = client.post(f"/api/posts/{post_id}/pin", headers=headers)
    assert pin.status_code == 200
    assert pin.json()["post"]["pinned"] is False

    # Delete
    deleted = client.delete(f"/api/posts/{post_id}", headers=headers)
    assert deleted.status_code == 200
    pub2 = client.get(f"/api/public/board/{board_code}")
    assert pub2.json()["postsCount"] == 0


def test_public_board_not_found() -> None:
    res = client.get("/api/public/board/XXXXXX")
    assert res.status_code == 404


def test_posts_require_auth() -> None:
    res = client.post(
        "/api/posts",
        json={
            "boardId": "x",
            "title": "Test",
            "body": "Matn",
            "category": "umumiy",
        },
    )
    assert res.status_code == 401
