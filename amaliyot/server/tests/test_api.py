"""AMALIYOT API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from amaliyot.server.main import app
from amaliyot.server.store import Store, store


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
    assert res.json()["app"] == "AMALIYOT"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "amaliyotchi" in meta["pillars"]
    assert "rahbar" in meta["pillars"]
    assert "tashkilot_vakili" in meta["pillars"]
    assert "mentor" in meta["pillars"]
    assert "koordinator" in meta["pillars"]
    assert "oqituvchi" in meta["pillars"]
    assert "kuzatuv" in meta["kinds"]
    assert "ishlab_chiqarish" in meta["kinds"]
    assert "pedagogik" in meta["kinds"]
    assert "laboratoriya" in meta["kinds"]
    assert "ofis" in meta["kinds"]
    assert "xizmat" in meta["kinds"]
    assert "bir_haftalik" in meta["rhythms"]
    assert "ikki_haftalik" in meta["rhythms"]
    assert "yozgi" in meta["rhythms"]
    assert "bitiruv_oldi" in meta["rhythms"]
    assert "kutilmoqda" in meta["statuses"]
    assert "jarayonda" in meta["statuses"]
    assert "tekshiruvda" in meta["statuses"]
    assert "qayta" in meta["statuses"]
    assert "qabul" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AAMAL"
    assert meta["ratingMin"] == 1
    assert meta["ratingMax"] == 5
    assert meta["talkCount"] >= 5

    pub = client.get("/api/public/panel/7AAMAL")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AAMAL"
    assert body["panel"]["school"] == "1-son maktab"
    assert body["panel"]["className"] == "7-A"
    assert all(e["status"] != "arxiv" for e in body["entries"])
    assert all("contact" not in e for e in body["entries"])
    assert body["talkCount"] >= 4
    assert body["acceptedCount"] >= 1
    assert body["waitingCount"] >= 1
    assert "Kuzatuv: Mahalla tibbiyot punkti" in [
        e["title"] for e in body["entries"]
    ]
    assert "AM-01/26" in [e["number"] for e in body["entries"]]


def test_public_submit_and_teacher_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AAMAL/entries",
        json={
            "title": "Ofis: Bank filialida hujjatlar",
            "kind": "ofis",
            "rhythm": "ikki_haftalik",
            "pillar": "amaliyotchi",
            "date": "2026-03-20",
            "className": "7-A",
            "author": "Nilufar Yusupova",
            "rating": 4,
            "practice": "Mijozlar navbatini boshqarish va arxivlash",
            "nextStep": "Mentor bahosini olish",
            "contact": "+998901112233",
            "notes": "Amaliyot uchun yangi ofis joylashuvi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "kutilmoqda"
    assert entry["pillarLabel"] == "Amaliyotchi"
    assert entry["kindLabel"] == "Ofis"
    assert entry["rhythmLabel"] == "Ikki haftalik"
    assert entry["isWaiting"] is True
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7AAMAL").json()
    assert any(
        e["title"] == "Ofis: Bank filialida hujjatlar"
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
            "name": "8-B Amaliyot",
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
            "number": "AM-21/26",
            "title": "Pedagogik: 3-sinfda dars yordami",
            "kind": "pedagogik",
            "rhythm": "oylik",
            "pillar": "rahbar",
            "date": "2026-04-01",
            "className": "8-B",
            "author": "Madina",
            "rating": 5,
            "practice": "Matematika darsida guruh ishini boshqarish",
            "nextStep": "Hisobotni e’lon qilish",
            "status": "kutilmoqda",
            "contact": "lola@maktab.uz",
            "notes": "Amaliyot pedagogik yozuvi.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "AM-21/26"
    assert entry_res.json()["entry"]["pillarLabel"] == "Rahbar"
    assert entry_res.json()["entry"]["isHigh"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "AM-21/26",
            "title": "Boshqa",
            "kind": "boshqa",
            "rhythm": "boshqa",
            "pillar": "boshqa",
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
            "number": "AM-22/26",
            "title": "Test",
            "kind": "uchrashuv",
            "rhythm": "oylik",
            "pillar": "amaliyotchi",
            "className": "1-A",
            "author": "Test",
            "rating": 3,
            "practice": "Noto‘g‘ri tur tekshiruvi uchun",
            "nextStep": "Noto‘g‘ri tur tekshiruvi uchun",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri yozuv turi.",
        },
    )
    assert bad.status_code == 400

    bad_rating = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "AM-23/26",
            "title": "Test",
            "kind": "kuzatuv",
            "rhythm": "oylik",
            "pillar": "rahbar",
            "className": "1-A",
            "author": "Test",
            "rating": 9,
            "practice": "Noto‘g‘ri foydalilik tekshiruvi",
            "nextStep": "Noto‘g‘ri foydalilik tekshiruvi",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri foydalilik darajasi.",
        },
    )
    assert bad_rating.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "qabul",
            "rating": 4,
            "notes": "Amaliyot sifatli, qabul qilindi.",
            "practice": "Matematika darsida guruh ishini boshqarish",
            "nextStep": "Hisobotni e’lon qilish",
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "qabul"
    assert toggled.json()["entry"]["rating"] == 4
    assert toggled.json()["entry"]["isAccepted"] is True
    assert toggled.json()["entry"]["isHigh"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    view = me.json()
    assert view["teacher"]["name"] == "Madina"
    assert view["panels"][0]["talkCount"] == 1
    assert view["panels"][0]["statusCounts"]["qabul"] == 1
    assert view["panels"][0]["averageRating"] == 4.0
    assert view["panels"][0]["entries"][0]["contact"] == "lola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["teacherName"] == "Madina"
    assert body["statusCounts"]["qabul"] == 1
    assert body["entries"][0]["title"] == "Pedagogik: 3-sinfda dars yordami"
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
            "kind": "kuzatuv",
            "rhythm": "oylik",
            "pillar": "amaliyotchi",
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
