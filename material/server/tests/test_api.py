"""MATERIAL API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from material.server.main import app
from material.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.staff = fresh.staff
    store.banks = fresh.banks
    store.entries = fresh.entries
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "MATERIAL"


def test_meta_and_demo_bank() -> None:
    meta = client.get("/api/meta").json()
    assert "dars_rejasi" in meta["materialTypes"]
    assert "taqdimot" in meta["materialTypes"]
    assert "varaqa" in meta["materialTypes"]
    assert "test" in meta["materialTypes"]
    assert "video" in meta["materialTypes"]
    assert "amaliyot" in meta["materialTypes"]
    assert "yangi" in meta["statuses"]
    assert "korildi" in meta["statuses"]
    assert "tasdiqlangan" in meta["statuses"]
    assert "nashr" in meta["statuses"]
    assert "yangilanish" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoBankCode"] == "7AMTRL"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/bank/7AMTRL")
    assert pub.status_code == 200
    body = pub.json()
    assert body["bank"]["code"] == "7AMTRL"
    assert body["bank"]["school"] == "1-son maktab"
    assert all(r["status"] != "arxiv" for r in body["entries"])
    assert all("contact" not in r for r in body["entries"])
    assert body["materialsCount"] >= 4
    assert body["publishedCount"] >= 1
    assert body["pagesTotal"] > 0
    assert "Matematika 7 — kvadrat tenglamalar dars rejasi" in [
        r["title"] for r in body["entries"]
    ]
    assert "MT-01/26" in [r["number"] for r in body["entries"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/bank/7AMTRL/entries",
        json={
            "title": "Biologiya — hujayra tuzilishi varaqasi",
            "materialType": "varaqa",
            "subject": "Biologiya",
            "grade": "8-sinf",
            "author": "G. Toshmatova",
            "pages": 2,
            "contact": "+998901112233",
            "note": "Yangi material loyihasi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "yangi"
    assert entry["materialTypeLabel"] == "Varaqa"
    assert "contact" not in entry

    pub = client.get("/api/public/bank/7AMTRL").json()
    assert any(
        r["title"] == "Biologiya — hujayra tuzilishi varaqasi"
        for r in pub["entries"]
    )

    reg = client.post(
        "/api/staff/register",
        json={"name": "Madina", "phone": "+998909998877"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/banks",
        headers=headers,
        json={
            "name": "12-son material banki",
            "school": "12-son maktab",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    bank_id = created.json()["bank"]["id"]
    bank_code = created.json()["bank"]["code"]
    assert created.json()["bank"]["term"] == "2025–2026"

    entry_res = client.post(
        "/api/entries",
        headers=headers,
        json={
            "bankId": bank_id,
            "number": "MT-21/26",
            "title": "Geografiya — iqlim zonalar taqdimoti",
            "materialType": "taqdimot",
            "subject": "Geografiya",
            "grade": "9-A",
            "author": "B. Saidov",
            "pages": 15,
            "status": "yangi",
            "contact": "kamola@maktab.uz",
            "note": "Slaydlar va savollar.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "MT-21/26"
    assert entry_res.json()["entry"]["materialTypeLabel"] == "Taqdimot"
    assert entry_res.json()["entry"]["hasPages"] is True
    assert entry_res.json()["entry"]["pages"] == 15

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "bankId": bank_id,
            "number": "MT-21/26",
            "title": "Boshqa",
            "materialType": "test",
            "subject": "Fan",
            "grade": "7",
            "author": "Muallif",
            "pages": 5,
            "contact": "+998901234567",
            "note": "Takroriy raqam tekshiruvi.",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "bankId": bank_id,
            "number": "MT-22/26",
            "title": "Noto‘g‘ri tur",
            "materialType": "sport_klubi",
            "subject": "Fan",
            "grade": "7",
            "author": "Muallif",
            "pages": 5,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri material turi.",
        },
    )
    assert bad.status_code == 400

    bad_pages = client.post(
        "/api/entries",
        headers=headers,
        json={
            "bankId": bank_id,
            "number": "MT-23/26",
            "title": "Noto‘g‘ri sahifa",
            "materialType": "dars_rejasi",
            "subject": "Fan",
            "grade": "7",
            "author": "Muallif",
            "pages": 600,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri sahifa oralig‘i.",
        },
    )
    assert bad_pages.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "nashr",
            "action": "Metodist nashr qildi.",
            "pages": 16,
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "nashr"
    assert toggled.json()["entry"]["hasAction"] is True
    assert toggled.json()["entry"]["isPublished"] is True
    assert toggled.json()["entry"]["pages"] == 16

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Madina"
    assert board_view["banks"][0]["materialsCount"] == 1
    assert board_view["banks"][0]["statusCounts"]["nashr"] == 1
    assert board_view["banks"][0]["publishedCount"] == 1
    assert board_view["banks"][0]["entries"][0]["contact"] == "kamola@maktab.uz"

    pub2 = client.get(f"/api/public/bank/{bank_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["bank"]["staffName"] == "Madina"
    assert body["statusCounts"]["nashr"] == 1
    assert body["entries"][0]["title"] == "Geografiya — iqlim zonalar taqdimoti"
    assert "contact" not in body["entries"][0]

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/bank/{bank_code}")
    assert pub3.json()["materialsCount"] == 0


def test_public_bank_not_found() -> None:
    res = client.get("/api/public/bank/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "bankId": "x",
            "title": "Test",
            "materialType": "dars_rejasi",
            "subject": "Fan",
            "grade": "7",
            "author": "Muallif",
            "pages": 5,
            "contact": "+998901234567",
            "note": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
