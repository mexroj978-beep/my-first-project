"""ORBITA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from orbita.server.main import app
from orbita.server.store import Store, store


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
    assert res.json()["app"] == "ORBITA"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "orbitchi" in meta["pillars"]
    assert "fizik" in meta["pillars"]
    assert "matematik" in meta["pillars"]
    assert "kuzatuvchi" in meta["pillars"]
    assert "hisobchi" in meta["pillars"]
    assert "mentor" in meta["pillars"]
    assert "sinfdosh" in meta["pillars"]
    assert "elliptik" in meta["kinds"]
    assert "doirasimon" in meta["kinds"]
    assert "balandlik" in meta["kinds"]
    assert "tezlik" in meta["kinds"]
    assert "period" in meta["kinds"]
    assert "inklinatsiya" in meta["kinds"]
    assert "fazasi" in meta["kinds"]
    assert "modellash" in meta["rhythms"]
    assert "hisoblash" in meta["rhythms"]
    assert "simulyatsiya" in meta["rhythms"]
    assert "kuzatuv" in meta["rhythms"]
    assert "solishtirish" in meta["rhythms"]
    assert "tahlil" in meta["rhythms"]
    assert "hisobot" in meta["rhythms"]
    assert "kutilmoqda" in meta["statuses"]
    assert "tekshiruvda" in meta["statuses"]
    assert "tasdiqlandi" in meta["statuses"]
    assert "qayta" in meta["statuses"]
    assert "bajarildi" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AORB"
    assert meta["ratingMin"] == 1
    assert meta["ratingMax"] == 5
    assert meta["talkCount"] >= 5

    pub = client.get("/api/public/panel/7AORB")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AORB"
    assert body["panel"]["school"] == "1-son maktab"
    assert body["panel"]["className"] == "7-A"
    assert all(e["status"] != "arxiv" for e in body["entries"])
    assert all("contact" not in e for e in body["entries"])
    assert body["talkCount"] >= 4
    assert body["acceptedCount"] >= 1
    assert body["waitingCount"] >= 1
    assert "Juma — LEO doirasimon orbit" in [e["title"] for e in body["entries"]]
    assert "OR-01/26" in [e["number"] for e in body["entries"]]


def test_public_submit_and_teacher_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AORB/entries",
        json={
            "title": "Yangi seshanba — GEO balandlik",
            "kind": "balandlik",
            "rhythm": "hisoblash",
            "pillar": "fizik",
            "date": "2026-09-25",
            "className": "7-A",
            "author": "Nilufar Yusupova",
            "rating": 4,
            "practice": "h≈35786 km; T=24 soat; v≈3.07 km/s",
            "nextStep": "Simulyatsiya bilan tekshirish",
            "contact": "+998901112233",
            "notes": "GEO balandlik hisobi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "kutilmoqda"
    assert entry["pillarLabel"] == "Fizik"
    assert entry["kindLabel"] == "Balandlik / apogey"
    assert entry["rhythmLabel"] == "Hisoblash"
    assert entry["isWaiting"] is True
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7AORB").json()
    assert any(e["title"] == "Yangi seshanba — GEO balandlik" for e in pub["entries"])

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
            "name": "8-B Orbita 2026",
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
            "number": "OR-21/26",
            "title": "Haftalik orbita hisoboti",
            "kind": "period",
            "rhythm": "hisobot",
            "pillar": "orbitchi",
            "date": "2026-10-20",
            "className": "8-B",
            "author": "Madina",
            "rating": 5,
            "practice": "4 ta hisob, 90 daqiqa",
            "nextStep": "Hisobotni doskaga chiqarish",
            "status": "kutilmoqda",
            "contact": "lola@maktab.uz",
            "notes": "Orbita klubi hisoboti uchun.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "OR-21/26"
    assert entry_res.json()["entry"]["pillarLabel"] == "Orbitchi"
    assert entry_res.json()["entry"]["isHigh"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "OR-21/26",
            "title": "Boshqa",
            "kind": "boshqa",
            "rhythm": "boshqa",
            "pillar": "orbitchi",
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
            "number": "OR-22/26",
            "title": "Test",
            "kind": "uchrashuv",
            "rhythm": "hisoblash",
            "pillar": "orbitchi",
            "className": "1-A",
            "author": "Test",
            "rating": 3,
            "practice": "Noto‘g‘ri tur tekshiruvi uchun",
            "nextStep": "Noto‘g‘ri tur tekshiruvi uchun",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri orbita turi.",
        },
    )
    assert bad.status_code == 400

    bad_rating = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "OR-23/26",
            "title": "Test",
            "kind": "period",
            "rhythm": "hisoblash",
            "pillar": "orbitchi",
            "className": "1-A",
            "author": "Test",
            "rating": 9,
            "practice": "Noto‘g‘ri sifat tekshiruvi",
            "nextStep": "Noto‘g‘ri sifat tekshiruvi",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri sifat bahosi.",
        },
    )
    assert bad_rating.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "bajarildi",
            "rating": 4,
            "notes": "Orbita hisoboti muvaffaqiyatli yakunlandi.",
            "practice": "4 ta hisob, 90 daqiqa",
            "nextStep": "Hisobotni doskaga chiqarish",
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
    assert body["entries"][0]["title"] == "Haftalik orbita hisoboti"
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
            "kind": "period",
            "rhythm": "hisoblash",
            "pillar": "orbitchi",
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
