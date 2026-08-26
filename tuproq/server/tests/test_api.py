"""TUPROQ API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from tuproq.server.main import app
from tuproq.server.store import Store, store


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
    assert res.json()["app"] == "TUPROQ"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "kuzatuvchi" in meta["pillars"]
    assert "biolog" in meta["pillars"]
    assert "bogbon" in meta["pillars"]
    assert "kimyogar" in meta["pillars"]
    assert "agronom" in meta["pillars"]
    assert "mentor" in meta["pillars"]
    assert "sinfdosh" in meta["pillars"]
    assert "ph" in meta["kinds"]
    assert "namlik" in meta["kinds"]
    assert "tekstura" in meta["kinds"]
    assert "rang" in meta["kinds"]
    assert "organika" in meta["kinds"]
    assert "tuzlilik" in meta["kinds"]
    assert "zichlik" in meta["kinds"]
    assert "kuzatuv" in meta["rhythms"]
    assert "olchov" in meta["rhythms"]
    assert "namuna" in meta["rhythms"]
    assert "foto" in meta["rhythms"]
    assert "laboratoriya" in meta["rhythms"]
    assert "solishtirish" in meta["rhythms"]
    assert "yozuv" in meta["rhythms"]
    assert "kutilmoqda" in meta["statuses"]
    assert "tekshiruvda" in meta["statuses"]
    assert "tasdiqlandi" in meta["statuses"]
    assert "qayta" in meta["statuses"]
    assert "bajarildi" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7ATPR"
    assert meta["ratingMin"] == 1
    assert meta["ratingMax"] == 5
    assert meta["talkCount"] >= 5

    pub = client.get("/api/public/panel/7ATPR")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7ATPR"
    assert body["panel"]["school"] == "1-son maktab"
    assert body["panel"]["className"] == "7-A"
    assert all(e["status"] != "arxiv" for e in body["entries"])
    assert all("contact" not in e for e in body["entries"])
    assert body["talkCount"] >= 4
    assert body["acceptedCount"] >= 1
    assert body["waitingCount"] >= 1
    assert "Bog‘ uchastkasi — pH" in [e["title"] for e in body["entries"]]
    assert "TP-01/26" in [e["number"] for e in body["entries"]]


def test_public_submit_and_teacher_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7ATPR/entries",
        json={
            "title": "Yangi gulzor — ertalab pH",
            "kind": "ph",
            "rhythm": "kuzatuv",
            "pillar": "kuzatuvchi",
            "date": "2026-09-25",
            "className": "7-A",
            "author": "Nilufar Yusupova",
            "rating": 4,
            "practice": "8 ta namuna, ertalab, pH 6.5",
            "nextStep": "Ertaga namlikni o‘lchash",
            "contact": "+998901112233",
            "notes": "Yangi tuproq kuzatuvi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "kutilmoqda"
    assert entry["pillarLabel"] == "Kuzatuvchi"
    assert entry["kindLabel"] == "pH / kislotalik"
    assert entry["rhythmLabel"] == "Dalada kuzatuv"
    assert entry["isWaiting"] is True
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7ATPR").json()
    assert any(e["title"] == "Yangi gulzor — ertalab pH" for e in pub["entries"])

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
            "name": "8-B Tuproq 2026",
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
            "number": "TP-21/26",
            "title": "Haftalik tuproq hisoboti",
            "kind": "namlik",
            "rhythm": "olchov",
            "pillar": "agronom",
            "date": "2026-10-20",
            "className": "8-B",
            "author": "Madina",
            "rating": 5,
            "practice": "24 ta namuna, laboratoriya, 20 daqiqa",
            "nextStep": "Namlik jadvalini doskaga chiqarish",
            "status": "kutilmoqda",
            "contact": "lola@maktab.uz",
            "notes": "Tuproq klubi hisoboti uchun.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "TP-21/26"
    assert entry_res.json()["entry"]["pillarLabel"] == "Agronom"
    assert entry_res.json()["entry"]["isHigh"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "TP-21/26",
            "title": "Boshqa",
            "kind": "boshqa",
            "rhythm": "boshqa",
            "pillar": "bogbon",
            "className": "1-A",
            "author": "Test",
            "rating": 3,
            "practice": "Takroriy raqam tekshiruvi uchun",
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
            "number": "TP-22/26",
            "title": "Test",
            "kind": "uchrashuv",
            "rhythm": "kuzatuv",
            "pillar": "kuzatuvchi",
            "className": "1-A",
            "author": "Test",
            "rating": 3,
            "practice": "Noto‘g‘ri tur tekshiruvi uchun",
            "nextStep": "Noto‘g‘ri tur tekshiruvi uchun",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri kuzatuv turi.",
        },
    )
    assert bad.status_code == 400

    bad_rating = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "TP-23/26",
            "title": "Test",
            "kind": "ph",
            "rhythm": "kuzatuv",
            "pillar": "kuzatuvchi",
            "className": "1-A",
            "author": "Test",
            "rating": 9,
            "practice": "Noto‘g‘ri aniqliq tekshiruvi",
            "nextStep": "Noto‘g‘ri aniqliq tekshiruvi",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri aniqliq bahosi.",
        },
    )
    assert bad_rating.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "bajarildi",
            "rating": 4,
            "notes": "Tuproq hisoboti muvaffaqiyatli yakunlandi.",
            "practice": "24 ta namuna, laboratoriya, 20 daqiqa",
            "nextStep": "Namlik jadvalini doskaga chiqarish",
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "bajarildi"
    assert toggled.json()["entry"]["rating"] == 4
    assert toggled.json()["entry"]["isAccepted"] is True
    assert toggled.json()["entry"]["isHigh"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    view = me.json()
    assert view["teacher"]["name"] == "Madina"
    assert view["panels"][0]["talkCount"] == 1
    assert view["panels"][0]["statusCounts"]["bajarildi"] == 1
    assert view["panels"][0]["averageRating"] == 4.0
    assert view["panels"][0]["entries"][0]["contact"] == "lola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["teacherName"] == "Madina"
    assert body["statusCounts"]["bajarildi"] == 1
    assert body["entries"][0]["title"] == "Haftalik tuproq hisoboti"
    assert "contact" not in body["entries"][0]

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/panel/{panel_code}")
    assert pub3.json()["talkCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "panelId": "x",
            "title": "Test",
            "kind": "ph",
            "rhythm": "kuzatuv",
            "pillar": "kuzatuvchi",
            "className": "1-A",
            "author": "Test",
            "rating": 3,
            "practice": "Avtorizatsiya tekshiruvi uchun",
            "nextStep": "Avtorizatsiya tekshiruvi uchun",
            "contact": "+998901234567",
            "notes": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
