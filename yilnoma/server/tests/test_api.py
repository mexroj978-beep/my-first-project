"""YILNOMA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from yilnoma.server.main import app
from yilnoma.server.store import Store, store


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
    assert res.json()["app"] == "YILNOMA"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "muharrir" in meta["pillars"]
    assert "fotosuratchi" in meta["pillars"]
    assert "oquvchi" in meta["pillars"]
    assert "oqituvchi" in meta["pillars"]
    assert "sinf_rahbar" in meta["pillars"]
    assert "ota_ona" in meta["pillars"]
    assert "tahririyat" in meta["pillars"]
    assert "xotira" in meta["kinds"]
    assert "surat" in meta["kinds"]
    assert "yutuq" in meta["kinds"]
    assert "iqtibos" in meta["kinds"]
    assert "tadbir" in meta["kinds"]
    assert "sinf_sahifa" in meta["kinds"]
    assert "matn" in meta["rhythms"]
    assert "foto_sahifa" in meta["rhythms"]
    assert "kollaj" in meta["rhythms"]
    assert "intervyu" in meta["rhythms"]
    assert "xronologiya" in meta["rhythms"]
    assert "grafik" in meta["rhythms"]
    assert "kutilmoqda" in meta["statuses"]
    assert "yozilmoqda" in meta["statuses"]
    assert "tahrirda" in meta["statuses"]
    assert "qayta" in meta["statuses"]
    assert "chop" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AYIL"
    assert meta["ratingMin"] == 1
    assert meta["ratingMax"] == 5
    assert meta["talkCount"] >= 5

    pub = client.get("/api/public/panel/7AYIL")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AYIL"
    assert body["panel"]["school"] == "1-son maktab"
    assert body["panel"]["className"] == "7-A"
    assert all(e["status"] != "arxiv" for e in body["entries"])
    assert all("contact" not in e for e in body["entries"])
    assert body["talkCount"] >= 4
    assert body["acceptedCount"] >= 1
    assert body["waitingCount"] >= 1
    assert "Xotira: Birinchi qo‘ng‘iroq" in [
        e["title"] for e in body["entries"]
    ]
    assert "YN-01/26" in [e["number"] for e in body["entries"]]


def test_public_submit_and_teacher_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AYIL/entries",
        json={
            "title": "Surat: Bahorgi sayr",
            "kind": "surat",
            "rhythm": "foto_sahifa",
            "pillar": "fotosuratchi",
            "date": "2026-03-21",
            "className": "7-A",
            "author": "Nilufar Yusupova",
            "rating": 4,
            "practice": "Rangli seriya; 8 ta kadr",
            "nextStep": "Eng yaxshi 3 tasini chop etish",
            "contact": "+998901112233",
            "notes": "Yangi yilnoma materiali.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "kutilmoqda"
    assert entry["pillarLabel"] == "Fotosuratchi"
    assert entry["kindLabel"] == "Surat"
    assert entry["rhythmLabel"] == "Foto-sahifa"
    assert entry["isWaiting"] is True
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7AYIL").json()
    assert any(
        e["title"] == "Surat: Bahorgi sayr"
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
            "name": "8-B Yilnoma 2026",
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
            "number": "YN-21/26",
            "title": "Yutuq: Fan olimpiadasi",
            "kind": "yutuq",
            "rhythm": "grafik",
            "pillar": "muharrir",
            "date": "2026-05-20",
            "className": "8-B",
            "author": "Madina",
            "rating": 5,
            "practice": "Medal foto + biografiya bloki",
            "nextStep": "Yutuqlar sahifasiga joylash",
            "status": "kutilmoqda",
            "contact": "lola@maktab.uz",
            "notes": "Yilnoma yutuqlari uchun.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "YN-21/26"
    assert entry_res.json()["entry"]["pillarLabel"] == "Muharrir"
    assert entry_res.json()["entry"]["isHigh"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "YN-21/26",
            "title": "Boshqa",
            "kind": "boshqa",
            "rhythm": "boshqa",
            "pillar": "tahririyat",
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
            "number": "YN-22/26",
            "title": "Test",
            "kind": "uchrashuv",
            "rhythm": "matn",
            "pillar": "muharrir",
            "className": "1-A",
            "author": "Test",
            "rating": 3,
            "practice": "Noto‘g‘ri tur tekshiruvi uchun",
            "nextStep": "Noto‘g‘ri tur tekshiruvi uchun",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri sahifa turi.",
        },
    )
    assert bad.status_code == 400

    bad_rating = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "YN-23/26",
            "title": "Test",
            "kind": "xotira",
            "rhythm": "matn",
            "pillar": "muharrir",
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
            "status": "chop",
            "rating": 4,
            "notes": "Material sifati yaxshi, chopga tayyor.",
            "practice": "Medal foto + biografiya bloki",
            "nextStep": "Yutuqlar sahifasiga joylash",
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "chop"
    assert toggled.json()["entry"]["rating"] == 4
    assert toggled.json()["entry"]["isAccepted"] is True
    assert toggled.json()["entry"]["isHigh"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    view = me.json()
    assert view["teacher"]["name"] == "Madina"
    assert view["panels"][0]["talkCount"] == 1
    assert view["panels"][0]["statusCounts"]["chop"] == 1
    assert view["panels"][0]["averageRating"] == 4.0
    assert view["panels"][0]["entries"][0]["contact"] == "lola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["teacherName"] == "Madina"
    assert body["statusCounts"]["chop"] == 1
    assert body["entries"][0]["title"] == "Yutuq: Fan olimpiadasi"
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
            "kind": "xotira",
            "rhythm": "matn",
            "pillar": "muharrir",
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
