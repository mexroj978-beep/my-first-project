"""ORINBOSAR API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from orinbosar.server.main import app
from orinbosar.server.store import Store, store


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
    assert res.json()["app"] == "ORINBOSAR"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "zavuch" in meta["pillars"]
    assert "oqituvchi" in meta["pillars"]
    assert "orinbosar" in meta["pillars"]
    assert "sinf_rahbar" in meta["pillars"]
    assert "metodist" in meta["pillars"]
    assert "kotib" in meta["pillars"]
    assert "rahbar" in meta["pillars"]
    assert "kasallik" in meta["kinds"]
    assert "kurs" in meta["kinds"]
    assert "tatil" in meta["kinds"]
    assert "safar" in meta["kinds"]
    assert "tadbir" in meta["kinds"]
    assert "shaxsiy" in meta["kinds"]
    assert "toliq_dars" in meta["rhythms"]
    assert "birlashtirish" in meta["rhythms"]
    assert "mustaqil" in meta["rhythms"]
    assert "video_dars" in meta["rhythms"]
    assert "boshqa_fan" in meta["rhythms"]
    assert "kutubxona" in meta["rhythms"]
    assert "kutilmoqda" in meta["statuses"]
    assert "belgilangan" in meta["statuses"]
    assert "tasdiqlangan" in meta["statuses"]
    assert "qayta" in meta["statuses"]
    assert "otkazildi" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AORI"
    assert meta["ratingMin"] == 1
    assert meta["ratingMax"] == 5
    assert meta["talkCount"] >= 5

    pub = client.get("/api/public/panel/7AORI")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AORI"
    assert body["panel"]["school"] == "1-son maktab"
    assert body["panel"]["className"] == "7-A"
    assert all(e["status"] != "arxiv" for e in body["entries"])
    assert all("contact" not in e for e in body["entries"])
    assert body["talkCount"] >= 4
    assert body["acceptedCount"] >= 1
    assert body["waitingCount"] >= 1
    assert "Matematika 3-dars — Alisher yo‘q" in [
        e["title"] for e in body["entries"]
    ]
    assert "OB-01/26" in [e["number"] for e in body["entries"]]


def test_public_submit_and_teacher_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AORI/entries",
        json={
            "title": "Fizika 4-dars — Kasallik",
            "kind": "kasallik",
            "rhythm": "toliq_dars",
            "pillar": "orinbosar",
            "date": "2026-03-21",
            "className": "7-A",
            "author": "Nilufar Yusupova",
            "rating": 4,
            "practice": "Nyuton qonunlari; to‘liq dars rejasi",
            "nextStep": "Kabinet 8, laboratoriya jihozlari",
            "contact": "+998901112233",
            "notes": "Yangi o‘rinbosarlik so‘rovi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "kutilmoqda"
    assert entry["pillarLabel"] == "O‘rinbosar"
    assert entry["kindLabel"] == "Kasallik"
    assert entry["rhythmLabel"] == "To‘liq dars"
    assert entry["isWaiting"] is True
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7AORI").json()
    assert any(
        e["title"] == "Fizika 4-dars — Kasallik"
        for e in pub["entries"]
    )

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
            "name": "8-B O‘rinbosar 2026",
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
            "number": "OB-21/26",
            "title": "Adabiyot 2-dars — Kurs",
            "kind": "kurs",
            "rhythm": "video_dars",
            "pillar": "zavuch",
            "date": "2026-05-20",
            "className": "8-B",
            "author": "Madina",
            "rating": 5,
            "practice": "Cho‘lpon she’rlari; video + muhokama",
            "nextStep": "Proektor va audio kolonka",
            "status": "kutilmoqda",
            "contact": "lola@maktab.uz",
            "notes": "O‘rinbosarlik uchun.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "OB-21/26"
    assert entry_res.json()["entry"]["pillarLabel"] == "Zavuch"
    assert entry_res.json()["entry"]["isHigh"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "OB-21/26",
            "title": "Boshqa",
            "kind": "boshqa",
            "rhythm": "boshqa",
            "pillar": "rahbar",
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
            "number": "OB-22/26",
            "title": "Test",
            "kind": "uchrashuv",
            "rhythm": "toliq_dars",
            "pillar": "zavuch",
            "className": "1-A",
            "author": "Test",
            "rating": 3,
            "practice": "Noto‘g‘ri sabab tekshiruvi uchun",
            "nextStep": "Noto‘g‘ri sabab tekshiruvi uchun",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri yo‘qlik sababi.",
        },
    )
    assert bad.status_code == 400

    bad_rating = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "OB-23/26",
            "title": "Test",
            "kind": "kasallik",
            "rhythm": "toliq_dars",
            "pillar": "zavuch",
            "className": "1-A",
            "author": "Test",
            "rating": 9,
            "practice": "Noto‘g‘ri muhimlik tekshiruvi",
            "nextStep": "Noto‘g‘ri muhimlik tekshiruvi",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri muhimlik darajasi.",
        },
    )
    assert bad_rating.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "otkazildi",
            "rating": 4,
            "notes": "Dars o‘tkazildi, hisobot tayyor.",
            "practice": "Cho‘lpon she’rlari; video + muhokama",
            "nextStep": "Proektor va audio kolonka",
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "otkazildi"
    assert toggled.json()["entry"]["rating"] == 4
    assert toggled.json()["entry"]["isAccepted"] is True
    assert toggled.json()["entry"]["isHigh"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    view = me.json()
    assert view["teacher"]["name"] == "Madina"
    assert view["panels"][0]["talkCount"] == 1
    assert view["panels"][0]["statusCounts"]["otkazildi"] == 1
    assert view["panels"][0]["averageRating"] == 4.0
    assert view["panels"][0]["entries"][0]["contact"] == "lola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["teacherName"] == "Madina"
    assert body["statusCounts"]["otkazildi"] == 1
    assert body["entries"][0]["title"] == "Adabiyot 2-dars — Kurs"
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
            "kind": "kasallik",
            "rhythm": "toliq_dars",
            "pillar": "zavuch",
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
