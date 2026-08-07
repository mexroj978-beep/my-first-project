"""TINGLASH API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from tinglash.server.main import app
from tinglash.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.teachers = fresh.teachers
    store.panels = fresh.panels
    store.entries = fresh.entries
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "TINGLASH"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "ona_tili" in meta["subjects"]
    assert "ingliz" in meta["subjects"]
    assert "matn" in meta["kinds"]
    assert "dialog" in meta["kinds"]
    assert "diktant" in meta["kinds"]
    assert "podcast" in meta["kinds"]
    assert "birinchi" in meta["stages"]
    assert "ikkinchi" in meta["stages"]
    assert "tahlil" in meta["stages"]
    assert "loyiha" in meta["statuses"]
    assert "tekshiruvda" in meta["statuses"]
    assert "tasdiqlangan" in meta["statuses"]
    assert "amalga" in meta["statuses"]
    assert "yopiq" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7ATING"
    assert meta["ratingMin"] == 1
    assert meta["ratingMax"] == 5
    assert meta["listensCount"] >= 5

    pub = client.get("/api/public/panel/7ATING")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7ATING"
    assert body["panel"]["school"] == "1-son maktab"
    assert body["panel"]["className"] == "7-A"
    assert all(e["status"] != "arxiv" for e in body["entries"])
    assert all("contact" not in e for e in body["entries"])
    assert body["listensCount"] >= 4
    assert body["approvedCount"] >= 1
    assert body["draftCount"] >= 1
    assert "Ekologiya haqidagi matnni tinglash" in [
        e["title"] for e in body["entries"]
    ]
    assert "L-01/26" in [e["number"] for e in body["entries"]]


def test_public_submit_and_teacher_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7ATING/entries",
        json={
            "title": "Yangiliklar audio yozuvi",
            "kind": "audio",
            "stage": "birinchi",
            "subject": "ona_tili",
            "date": "2026-03-20",
            "className": "7-A",
            "author": "Nilufar Yusupova",
            "rating": 4,
            "insight": "Asosiy xabarlarni ushladi; tafsilotlar qisman",
            "nextStep": "Qayta tinglab, 5 ta kalit so‘z yozish",
            "contact": "+998901112233",
            "notes": "Ona tili listening mashqi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "loyiha"
    assert entry["subjectLabel"] == "Ona tili"
    assert entry["kindLabel"] == "Audio yozuv"
    assert entry["stageLabel"] == "Birinchi tinglash"
    assert entry["isDraft"] is True
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7ATING").json()
    assert any(e["title"] == "Yangiliklar audio yozuvi" for e in pub["entries"])

    reg = client.post(
        "/api/teachers/register",
        json={"name": "Madina", "phone": "+998909998877"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/panels",
        headers=headers,
        json={
            "name": "8-B tinglash",
            "school": "12-son maktab",
            "className": "8-B",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    panel_id = created.json()["panel"]["id"]
    panel_code = created.json()["panel"]["code"]
    assert created.json()["panel"]["className"] == "8-B"
    assert created.json()["panel"]["term"] == "2025–2026"

    entry_res = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "L-21/26",
            "title": "Fan podcasti — kosmos",
            "kind": "podcast",
            "stage": "tahlil",
            "subject": "informatika",
            "date": "2026-04-01",
            "className": "8-B",
            "author": "Madina",
            "rating": 5,
            "insight": "Asosiy g‘oya va raqamlarni aniq yozdi",
            "nextStep": "Video versiyasida solishtirish",
            "status": "loyiha",
            "contact": "lola@maktab.uz",
            "notes": "STEM tinglash mashqi.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "L-21/26"
    assert entry_res.json()["entry"]["subjectLabel"] == "Informatika"
    assert entry_res.json()["entry"]["isHigh"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "L-21/26",
            "title": "Boshqa",
            "kind": "boshqa",
            "stage": "boshqa",
            "subject": "boshqa",
            "className": "1-A",
            "author": "Test",
            "rating": 3,
            "insight": "Takroriy raqam tekshiruvi uchun",
            "nextStep": "Takroriy raqam tekshiruvi uchun",
            "contact": "+998901234567",
            "notes": "Takroriy raqam tekshiruvi uchun.",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "L-22/26",
            "title": "Test",
            "kind": "monolog",
            "stage": "birinchi",
            "subject": "ona_tili",
            "className": "1-A",
            "author": "Test",
            "rating": 3,
            "insight": "Noto‘g‘ri tur tekshiruvi uchun",
            "nextStep": "Noto‘g‘ri tur tekshiruvi uchun",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri tinglash turi.",
        },
    )
    assert bad.status_code == 400

    bad_rating = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "L-23/26",
            "title": "Test",
            "kind": "matn",
            "stage": "birinchi",
            "subject": "ona_tili",
            "className": "1-A",
            "author": "Test",
            "rating": 9,
            "insight": "Noto‘g‘ri baho tekshiruvi",
            "nextStep": "Noto‘g‘ri baho tekshiruvi",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri baho.",
        },
    )
    assert bad_rating.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "tasdiqlangan",
            "rating": 4,
            "notes": "Metodbirlashmada muhokama qilindi.",
            "insight": "Asosiy g‘oya va raqamlarni aniq yozdi",
            "nextStep": "Video versiyasida solishtirish",
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "tasdiqlangan"
    assert toggled.json()["entry"]["rating"] == 4
    assert toggled.json()["entry"]["isApproved"] is True
    assert toggled.json()["entry"]["isHigh"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    view = me.json()
    assert view["teacher"]["name"] == "Madina"
    assert view["panels"][0]["listensCount"] == 1
    assert view["panels"][0]["statusCounts"]["tasdiqlangan"] == 1
    assert view["panels"][0]["averageRating"] == 4.0
    assert view["panels"][0]["entries"][0]["contact"] == "lola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["teacherName"] == "Madina"
    assert body["statusCounts"]["tasdiqlangan"] == 1
    assert body["entries"][0]["title"] == "Fan podcasti — kosmos"
    assert "contact" not in body["entries"][0]

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/panel/{panel_code}")
    assert pub3.json()["listensCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "panelId": "x",
            "title": "Test",
            "kind": "matn",
            "stage": "birinchi",
            "subject": "ona_tili",
            "className": "1-A",
            "author": "Test",
            "rating": 3,
            "insight": "Avtorizatsiya tekshiruvi uchun",
            "nextStep": "Avtorizatsiya tekshiruvi uchun",
            "contact": "+998901234567",
            "notes": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
