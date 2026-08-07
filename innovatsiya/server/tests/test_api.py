"""INNOVATSIYA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from innovatsiya.server.main import app
from innovatsiya.server.store import Store, store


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
    assert res.json()["app"] == "INNOVATSIYA"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "talim" in meta["subjects"]
    assert "stem" in meta["subjects"]
    assert "raqamli" in meta["subjects"]
    assert "goya" in meta["kinds"]
    assert "prototip" in meta["kinds"]
    assert "tajriba" in meta["kinds"]
    assert "loyiha" in meta["kinds"]
    assert "natija" in meta["kinds"]
    assert "taklif" in meta["kinds"]
    assert "goya" in meta["stages"]
    assert "tadqiq" in meta["stages"]
    assert "sinov" in meta["stages"]
    assert "joriy" in meta["stages"]
    assert "kutilmoqda" in meta["statuses"]
    assert "jarayonda" in meta["statuses"]
    assert "tekshiruvda" in meta["statuses"]
    assert "qayta" in meta["statuses"]
    assert "qabul" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AINNV"
    assert meta["ratingMin"] == 1
    assert meta["ratingMax"] == 5
    assert meta["ideaCount"] >= 5

    pub = client.get("/api/public/panel/7AINNV")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AINNV"
    assert body["panel"]["school"] == "1-son maktab"
    assert body["panel"]["className"] == "7-A"
    assert all(e["status"] != "arxiv" for e in body["entries"])
    assert all("contact" not in e for e in body["entries"])
    assert body["ideaCount"] >= 4
    assert body["acceptedCount"] >= 1
    assert body["waitingCount"] >= 1
    assert "G‘oya: Smart davomat doskasi" in [e["title"] for e in body["entries"]]
    assert "IN-01/26" in [e["number"] for e in body["entries"]]


def test_public_submit_and_teacher_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AINNV/entries",
        json={
            "title": "G‘oya: Sinf energiya monitoringi",
            "kind": "goya",
            "stage": "tadqiq",
            "subject": "ekologiya",
            "date": "2026-03-20",
            "className": "7-A",
            "author": "Nilufar Yusupova",
            "rating": 4,
            "insight": "Elektr sarfini o‘lchash va tejash",
            "nextStep": "Sensorlar ro‘yxatini tuzish",
            "contact": "+998901112233",
            "notes": "Innovatsiya uchun g‘oya.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "kutilmoqda"
    assert entry["subjectLabel"] == "Ekologiya"
    assert entry["kindLabel"] == "G‘oya"
    assert entry["stageLabel"] == "Tadqiq"
    assert entry["isWaiting"] is True
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7AINNV").json()
    assert any(
        e["title"] == "G‘oya: Sinf energiya monitoringi"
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
            "name": "8-B Innovatsiya",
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
            "number": "IN-21/26",
            "title": "Tajriba: STEM mini-lab",
            "kind": "tajriba",
            "stage": "sinov",
            "subject": "stem",
            "date": "2026-04-01",
            "className": "8-B",
            "author": "Madina",
            "rating": 5,
            "insight": "Arzon materiallar bilan laboratoriya",
            "nextStep": "Sinov darsini o‘tkazish",
            "status": "kutilmoqda",
            "contact": "lola@maktab.uz",
            "notes": "Innovatsiya tajribasi.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "IN-21/26"
    assert entry_res.json()["entry"]["subjectLabel"] == "STEM"
    assert entry_res.json()["entry"]["isHigh"] is True

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "IN-21/26",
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
            "number": "IN-22/26",
            "title": "Test",
            "kind": "tashabbus",
            "stage": "sinov",
            "subject": "talim",
            "className": "1-A",
            "author": "Test",
            "rating": 3,
            "insight": "Noto‘g‘ri tur tekshiruvi uchun",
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
            "number": "IN-23/26",
            "title": "Test",
            "kind": "goya",
            "stage": "goya",
            "subject": "talim",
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
            "status": "qabul",
            "rating": 4,
            "notes": "Ish sifatli, qabul qilindi.",
            "insight": "Arzon materiallar bilan laboratoriya",
            "nextStep": "Sinov darsini o‘tkazish",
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
    assert view["panels"][0]["ideaCount"] == 1
    assert view["panels"][0]["statusCounts"]["qabul"] == 1
    assert view["panels"][0]["averageRating"] == 4.0
    assert view["panels"][0]["entries"][0]["contact"] == "lola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["teacherName"] == "Madina"
    assert body["statusCounts"]["qabul"] == 1
    assert body["entries"][0]["title"] == "Tajriba: STEM mini-lab"
    assert "contact" not in body["entries"][0]

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/panel/{panel_code}")
    assert pub3.json()["ideaCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "panelId": "x",
            "title": "Test",
            "kind": "goya",
            "stage": "goya",
            "subject": "talim",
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
