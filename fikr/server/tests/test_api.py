"""FIKR API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from fikr.server.main import app
from fikr.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.coordinators = fresh.coordinators
    store.boards = fresh.boards
    store.feedbacks = fresh.feedbacks
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "FIKR"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "dars" in meta["themes"]
    assert "muloqot" in meta["themes"]
    assert "xavfsizlik" in meta["themes"]
    assert "ovqat" in meta["themes"]
    assert "sport" in meta["themes"]
    assert "tartib" in meta["themes"]
    assert "tolov" in meta["themes"]
    assert meta["segments"] == ["tanqidchi", "neytral", "tarafdor"]
    assert "yangi" in meta["statuses"]
    assert "korib_chiqilmoqda" in meta["statuses"]
    assert "javob_berildi" in meta["statuses"]
    assert "yopildi" in meta["statuses"]
    assert "rad_etildi" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoBoardCode"] == "7AFIKR"
    assert meta["npsMin"] == 0
    assert meta["npsMax"] == 10
    assert meta["feedbacksCount"] >= 5

    pub = client.get("/api/public/board/7AFIKR")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["code"] == "7AFIKR"
    assert body["board"]["school"] == "1-son maktab"
    assert all(f["status"] != "arxiv" for f in body["feedbacks"])
    assert all("contact" not in f for f in body["feedbacks"])
    assert body["feedbacksCount"] >= 4
    assert body["detractorCount"] >= 1
    assert body["promoterCount"] >= 1
    assert body["npsIndex"] is not None
    assert body["averageNps"] is not None
    assert "Darsda uy vazifasi haddan ortiq" in [f["title"] for f in body["feedbacks"]]
    assert "F-01/26" in [f["number"] for f in body["feedbacks"]]


def test_public_submit_and_coordinator_flow() -> None:
    submitted = client.post(
        "/api/public/board/7AFIKR/feedbacks",
        json={
            "title": "Turniket xabari kechikadi",
            "theme": "muloqot",
            "nps": 3,
            "authorName": "Ota — Bobur",
            "contact": "+998901112233",
            "body": "Farzandim kirganda Telegram xabar 20 daqiqa kechikib keladi.",
        },
    )
    assert submitted.status_code == 200
    feedback = submitted.json()["feedback"]
    assert feedback["status"] == "yangi"
    assert feedback["themeLabel"] == "Muloqot"
    assert feedback["nps"] == 3
    assert feedback["segment"] == "tanqidchi"
    assert feedback["isDetractor"] is True
    assert "contact" not in feedback

    pub = client.get("/api/public/board/7AFIKR").json()
    assert any(f["title"] == "Turniket xabari kechikadi" for f in pub["feedbacks"])

    reg = client.post(
        "/api/coordinators/register",
        json={"name": "Madina", "phone": "+998909998877"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/boards",
        headers=headers,
        json={
            "name": "12-son fikr",
            "school": "12-son maktab",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    board_id = created.json()["board"]["id"]
    board_code = created.json()["board"]["code"]
    assert created.json()["board"]["term"] == "2025–2026"

    entry = client.post(
        "/api/feedbacks",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "F-21/26",
            "title": "To‘lov eslatmasi aniq",
            "theme": "tolov",
            "nps": 9,
            "status": "yangi",
            "authorName": "Ona — Lola",
            "contact": "lola@maktab.uz",
            "body": "SMS orqali muddat oldindan keladi — qulay.",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["feedback"]["id"]
    assert entry.json()["feedback"]["number"] == "F-21/26"
    assert entry.json()["feedback"]["themeLabel"] == "To‘lovlar"
    assert entry.json()["feedback"]["isPromoter"] is True
    assert entry.json()["feedback"]["isOpen"] is True

    dup = client.post(
        "/api/feedbacks",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "F-21/26",
            "title": "Boshqa",
            "theme": "dars",
            "nps": 5,
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Takroriy raqam tekshiruvi uchun.",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/feedbacks",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "F-22/26",
            "title": "Test",
            "theme": "astronomiya",
            "nps": 5,
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Noto‘g‘ri mavzu tekshiruvi.",
        },
    )
    assert bad.status_code == 400

    bad_nps = client.post(
        "/api/feedbacks",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "F-23/26",
            "title": "Test",
            "theme": "dars",
            "nps": 15,
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Noto‘g‘ri NPS ball.",
        },
    )
    assert bad_nps.status_code == 422

    toggled = client.patch(
        f"/api/feedbacks/{entry_id}/status",
        headers=headers,
        json={"status": "javob_berildi", "reply": "Rahmat — tizimni saqlaymiz."},
    )
    assert toggled.status_code == 200
    assert toggled.json()["feedback"]["status"] == "javob_berildi"
    assert toggled.json()["feedback"]["hasReply"] is True
    assert toggled.json()["feedback"]["isReplied"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["coordinator"]["name"] == "Madina"
    assert board_view["boards"][0]["feedbacksCount"] == 1
    assert board_view["boards"][0]["statusCounts"]["javob_berildi"] == 1
    assert board_view["boards"][0]["npsIndex"] == 100.0
    assert board_view["boards"][0]["feedbacks"][0]["contact"] == "lola@maktab.uz"

    pub2 = client.get(f"/api/public/board/{board_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["board"]["coordinatorName"] == "Madina"
    assert body["statusCounts"]["javob_berildi"] == 1
    assert body["feedbacks"][0]["title"] == "To‘lov eslatmasi aniq"
    assert "contact" not in body["feedbacks"][0]

    deleted = client.delete(f"/api/feedbacks/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/board/{board_code}")
    assert pub3.json()["feedbacksCount"] == 0


def test_public_board_not_found() -> None:
    res = client.get("/api/public/board/XXXXXX")
    assert res.status_code == 404


def test_feedbacks_require_auth() -> None:
    res = client.post(
        "/api/feedbacks",
        json={
            "boardId": "x",
            "title": "Test",
            "theme": "dars",
            "nps": 5,
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
