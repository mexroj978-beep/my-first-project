"""SIFAT API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from sifat.server.main import app
from sifat.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.staff = fresh.staff
    store.panels = fresh.panels
    store.reviews = fresh.reviews
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "SIFAT"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "oshxona" in meta["areas"]
    assert "tozalik" in meta["areas"]
    assert "dars" in meta["areas"]
    assert "kutubxona" in meta["areas"]
    assert "sport" in meta["areas"]
    assert "transport" in meta["areas"]
    assert "medpunkt" in meta["areas"]
    assert meta["scores"] == [1, 2, 3, 4, 5]
    assert "yangi" in meta["statuses"]
    assert "korib_chiqilmoqda" in meta["statuses"]
    assert "qabul_qilindi" in meta["statuses"]
    assert "chora_korildi" in meta["statuses"]
    assert "rad_etildi" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7ASIFT"
    assert meta["reviewsCount"] >= 5

    pub = client.get("/api/public/panel/7ASIFT")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7ASIFT"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(r["status"] != "arxiv" for r in body["reviews"])
    assert all("contact" not in r for r in body["reviews"])
    assert body["reviewsCount"] >= 4
    assert body["lowCount"] >= 1
    assert body["averageScore"] > 0
    assert "Oshxona menyusi bir xil" in [r["title"] for r in body["reviews"]]
    assert "S-01/26" in [r["number"] for r in body["reviews"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7ASIFT/reviews",
        json={
            "title": "Medpunkt navbati uzun",
            "area": "medpunkt",
            "score": 2,
            "authorName": "Sardor",
            "contact": "+998901112233",
            "body": "Tushlikda 15 daqiqadan ortiq kutishga to‘g‘ri keladi.",
        },
    )
    assert submitted.status_code == 200
    review = submitted.json()["review"]
    assert review["status"] == "yangi"
    assert review["areaLabel"] == "Medpunkt"
    assert review["score"] == 2
    assert review["isLow"] is True
    assert "contact" not in review

    pub = client.get("/api/public/panel/7ASIFT").json()
    assert any(r["title"] == "Medpunkt navbati uzun" for r in pub["reviews"])

    reg = client.post(
        "/api/staff/register",
        json={"name": "Madina", "phone": "+998909998877"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/panels",
        headers=headers,
        json={
            "name": "12-son sifat",
            "school": "12-son maktab",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    panel_id = created.json()["panel"]["id"]
    panel_code = created.json()["panel"]["code"]
    assert created.json()["panel"]["term"] == "2025–2026"

    entry = client.post(
        "/api/reviews",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "S-21/26",
            "title": "Kutubxona tinchligi",
            "area": "kutubxona",
            "score": 5,
            "status": "yangi",
            "authorName": "7-A",
            "contact": "7a@maktab.uz",
            "body": "O‘qish zali juda qulay va tinch.",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["review"]["id"]
    assert entry.json()["review"]["number"] == "S-21/26"
    assert entry.json()["review"]["areaLabel"] == "Kutubxona"
    assert entry.json()["review"]["isHigh"] is True
    assert entry.json()["review"]["isOpen"] is True

    dup = client.post(
        "/api/reviews",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "S-21/26",
            "title": "Boshqa",
            "area": "dars",
            "score": 3,
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Takroriy raqam tekshiruvi uchun.",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/reviews",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "S-22/26",
            "title": "Test",
            "area": "astronomiya",
            "score": 3,
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Noto‘g‘ri yo‘nalish tekshiruvi.",
        },
    )
    assert bad.status_code == 400

    bad_score = client.post(
        "/api/reviews",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "S-23/26",
            "title": "Test",
            "area": "oshxona",
            "score": 9,
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Noto‘g‘ri ball.",
        },
    )
    assert bad_score.status_code == 422

    toggled = client.patch(
        f"/api/reviews/{entry_id}/status",
        headers=headers,
        json={"status": "chora_korildi", "action": "Kutubxona soati uzaytirildi."},
    )
    assert toggled.status_code == 200
    assert toggled.json()["review"]["status"] == "chora_korildi"
    assert toggled.json()["review"]["hasAction"] is True
    assert toggled.json()["review"]["isActed"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Madina"
    assert board_view["panels"][0]["reviewsCount"] == 1
    assert board_view["panels"][0]["statusCounts"]["chora_korildi"] == 1
    assert board_view["panels"][0]["averageScore"] == 5.0
    assert board_view["panels"][0]["reviews"][0]["contact"] == "7a@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["staffName"] == "Madina"
    assert body["statusCounts"]["chora_korildi"] == 1
    assert body["reviews"][0]["title"] == "Kutubxona tinchligi"
    assert "contact" not in body["reviews"][0]

    deleted = client.delete(f"/api/reviews/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/panel/{panel_code}")
    assert pub3.json()["reviewsCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_reviews_require_auth() -> None:
    res = client.post(
        "/api/reviews",
        json={
            "panelId": "x",
            "title": "Test",
            "area": "oshxona",
            "score": 3,
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
