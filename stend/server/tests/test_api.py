"""STEND API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from stend.server.main import app
from stend.server.store import Store, store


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
    assert res.json()["app"] == "STEND"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "dizayner" in meta["pillars"]
    assert "muharrir" in meta["pillars"]
    assert "joylashtiruvchi" in meta["pillars"]
    assert "moderator" in meta["pillars"]
    assert "tashkilotchi" in meta["pillars"]
    assert "ota_ona" in meta["pillars"]
    assert "fan" in meta["kinds"]
    assert "tarix" in meta["kinds"]
    assert "ekolog" in meta["kinds"]
    assert "ijod" in meta["kinds"]
    assert "sport" in meta["kinds"]
    assert "xavfsizlik" in meta["kinds"]
    assert "foje" in meta["rhythms"]
    assert "koridor" in meta["rhythms"]
    assert "kutubxona" in meta["rhythms"]
    assert "oshxona" in meta["rhythms"]
    assert "hovli" in meta["rhythms"]
    assert "mobil" in meta["rhythms"]
    assert "kutilmoqda" in meta["statuses"]
    assert "jarayonda" in meta["statuses"]
    assert "tekshiruvda" in meta["statuses"]
    assert "qayta" in meta["statuses"]
    assert "qabul" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7ASTE"
    assert meta["ratingMin"] == 1
    assert meta["ratingMax"] == 5
    assert meta["talkCount"] >= 5

    pub = client.get("/api/public/panel/7ASTE")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7ASTE"
    assert body["panel"]["school"] == "1-son maktab"
    assert body["panel"]["className"] == "7-A"
    assert all(e["status"] != "arxiv" for e in body["entries"])
    assert all("contact" not in e for e in body["entries"])
    assert body["talkCount"] >= 4
    assert body["acceptedCount"] >= 1
    assert body["waitingCount"] >= 1
    assert "Fan: Tabiat fanlari burchagi" in [
        e["title"] for e in body["entries"]
    ]
    assert "ST-01/26" in [e["number"] for e in body["entries"]]


def test_public_submit_and_teacher_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7ASTE/entries",
        json={
            "title": "Sport: Stadion yo‘riqnomasi",
            "kind": "sport",
            "rhythm": "hovli",
            "pillar": "dizayner",
            "date": "2026-03-21",
            "className": "7-A",
            "author": "Nilufar Yusupova",
            "rating": 4,
            "practice": "Qoidalar + sxema; 2 ta panel",
            "nextStep": "Hovliga o‘rnatish",
            "contact": "+998901112233",
            "notes": "Yangi stend materiali.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "kutilmoqda"
    assert entry["pillarLabel"] == "Dizayner"
    assert entry["kindLabel"] == "Sport"
    assert entry["rhythmLabel"] == "Hovli"
    assert entry["isWaiting"] is True
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7ASTE").json()
    assert any(
        e["title"] == "Sport: Stadion yo‘riqnomasi"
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
            "name": "8-B Stend paneli",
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
            "number": "ST-21/26",
            "title": "Xavfsizlik: Evakuatsiya stendi",
            "kind": "xavfsizlik",
            "rhythm": "foje",
            "pillar": "moderator",
            "date": "2026-05-20",
            "className": "8-B",
            "author": "Madina",
            "rating": 5,
            "practice": "Yo‘nalishlar sxemasi; 4 ta qoida",
            "nextStep": "Foje kirishiga montaj",
            "status": "kutilmoqda",
            "contact": "lola@maktab.uz",
            "notes": "Xavfsizlik stendi uchun.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "ST-21/26"
    assert entry_res.json()["entry"]["pillarLabel"] == "Moderator"
    assert entry_res.json()["entry"]["isHigh"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "ST-21/26",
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
            "number": "ST-22/26",
            "title": "Test",
            "kind": "uchrashuv",
            "rhythm": "foje",
            "pillar": "dizayner",
            "className": "1-A",
            "author": "Test",
            "rating": 3,
            "practice": "Noto‘g‘ri tur tekshiruvi uchun",
            "nextStep": "Noto‘g‘ri tur tekshiruvi uchun",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri stend turi.",
        },
    )
    assert bad.status_code == 400

    bad_rating = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "ST-23/26",
            "title": "Test",
            "kind": "fan",
            "rhythm": "koridor",
            "pillar": "muharrir",
            "className": "1-A",
            "author": "Test",
            "rating": 9,
            "practice": "Noto‘g‘ri ko‘rinish tekshiruvi",
            "nextStep": "Noto‘g‘ri ko‘rinish tekshiruvi",
            "contact": "+998901234567",
            "notes": "Noto‘g‘ri ko‘rinish darajasi.",
        },
    )
    assert bad_rating.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "qabul",
            "rating": 4,
            "notes": "Stend sifati yaxshi, qabul qilindi.",
            "practice": "Yo‘nalishlar sxemasi; 4 ta qoida",
            "nextStep": "Foje kirishiga montaj",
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
    assert body["entries"][0]["title"] == "Xavfsizlik: Evakuatsiya stendi"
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
            "kind": "fan",
            "rhythm": "koridor",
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
