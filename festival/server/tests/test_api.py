"""FESTIVAL API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from festival.server.main import app
from festival.server.store import Store, store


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
    assert res.json()["app"] == "FESTIVAL"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "ijrochi" in meta["pillars"]
    assert "boshlovchi" in meta["pillars"]
    assert "kongilli" in meta["pillars"]
    assert "hakam" in meta["pillars"]
    assert "tashkilotchi" in meta["pillars"]
    assert "ota_ona" in meta["pillars"]
    assert "konsert" in meta["kinds"]
    assert "spektakl" in meta["kinds"]
    assert "korgazma" in meta["kinds"]
    assert "usta_dars" in meta["kinds"]
    assert "yarmarka" in meta["kinds"]
    assert "sport_shou" in meta["kinds"]
    assert "ochiq_sahna" in meta["rhythms"]
    assert "pavilon" in meta["rhythms"]
    assert "master_klass" in meta["rhythms"]
    assert "parad" in meta["rhythms"]
    assert "kechki" in meta["rhythms"]
    assert "kunduzgi" in meta["rhythms"]
    assert "kutilmoqda" in meta["statuses"]
    assert "jarayonda" in meta["statuses"]
    assert "tekshiruvda" in meta["statuses"]
    assert "qayta" in meta["statuses"]
    assert "qabul" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AFEST"
    assert meta["ratingMin"] == 1
    assert meta["ratingMax"] == 5
    assert meta["talkCount"] >= 5

    pub = client.get("/api/public/panel/7AFEST")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AFEST"
    assert body["panel"]["school"] == "1-son maktab"
    assert body["panel"]["className"] == "7-A"
    assert all(e["status"] != "arxiv" for e in body["entries"])
    assert all("contact" not in e for e in body["entries"])
    assert body["talkCount"] >= 4
    assert body["acceptedCount"] >= 1
    assert body["waitingCount"] >= 1
    assert "Konsert: Bahor ovozlari" in [
        e["title"] for e in body["entries"]
    ]
    assert "FS-01/26" in [e["number"] for e in body["entries"]]


def test_public_submit_and_teacher_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AFEST/entries",
        json={
            "title": "Konsert: Jazz ansambli",
            "kind": "konsert",
            "rhythm": "ochiq_sahna",
            "pillar": "ijrochi",
            "date": "2026-05-18",
            "className": "7-A",
            "author": "Nilufar Yusupova",
            "rating": 4,
            "practice": "Saxofon + pianino; 12 daqiqalik set",
            "nextStep": "Sahna tartibini yakunlash",
            "contact": "+998901112233",
            "notes": "Yangi konsert dasturi uchun ariza.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "kutilmoqda"
    assert entry["pillarLabel"] == "Ijrochi"
    assert entry["kindLabel"] == "Konsert"
    assert entry["rhythmLabel"] == "Ochiq sahna"
    assert entry["isWaiting"] is True
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7AFEST").json()
    assert any(
        e["title"] == "Konsert: Jazz ansambli"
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
            "name": "8-B Festival",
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
            "number": "FS-21/26",
            "title": "Ko‘rgazma: Foto lavhalar",
            "kind": "korgazma",
            "rhythm": "pavilon",
            "pillar": "boshlovchi",
            "date": "2026-05-20",
            "className": "8-B",
            "author": "Madina",
            "rating": 5,
            "practice": "20 ta foto stendi; QR izohlar bilan",
            "nextStep": "Yoritishni tekshirish",
            "status": "kutilmoqda",
            "contact": "lola@maktab.uz",
            "notes": "Ko‘rgazma festival yozuvi.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "FS-21/26"
    assert entry_res.json()["entry"]["pillarLabel"] == "Boshlovchi"
    assert entry_res.json()["entry"]["isHigh"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "FS-21/26",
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
            "number": "FS-22/26",
            "title": "Test",
            "kind": "uchrashuv",
            "rhythm": "ochiq_sahna",
            "pillar": "ijrochi",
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
            "number": "FS-23/26",
            "title": "Test",
            "kind": "konsert",
            "rhythm": "ochiq_sahna",
            "pillar": "ijrochi",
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
            "notes": "Dastur sifatli, qabul qilindi.",
            "practice": "20 ta foto stendi; QR izohlar bilan",
            "nextStep": "Yoritishni tekshirish",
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
    assert body["entries"][0]["title"] == "Ko‘rgazma: Foto lavhalar"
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
            "kind": "konsert",
            "rhythm": "ochiq_sahna",
            "pillar": "ijrochi",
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
