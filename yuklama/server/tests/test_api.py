"""YUKLAMA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from yuklama.server.main import app
from yuklama.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.staff = fresh.staff
    store.panels = fresh.panels
    store.loads = fresh.loads
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "YUKLAMA"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "matematika" in meta["subjects"]
    assert "ona_tili" in meta["subjects"]
    assert "ingliz" in meta["subjects"]
    assert "informatika" in meta["subjects"]
    assert "jismoniy" in meta["subjects"]
    assert "reja" in meta["statuses"]
    assert "tasdiqlangan" in meta["statuses"]
    assert "qayta_korib" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AYKLM"
    assert meta["defaultStavkaHours"] == 18.0
    assert meta["loadsCount"] >= 5

    pub = client.get("/api/public/panel/7AYKLM")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AYKLM"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(r["status"] != "arxiv" for r in body["loads"])
    assert all("contact" not in r for r in body["loads"])
    assert body["loadsCount"] >= 4
    assert body["overloadCount"] >= 1
    assert body["totalHours"] > 0
    assert body["averageLoadPct"] > 0
    assert "Aziza Karimova" in [r["teacherName"] for r in body["loads"]]
    assert "Y-01/26" in [r["number"] for r in body["loads"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AYKLM/loads",
        json={
            "teacherName": "Sardor",
            "subject": "fizika",
            "className": "10-B",
            "weeklyHours": 24,
            "stavkaHours": 18,
            "contact": "+998901112233",
            "note": "Qo‘shimcha laboratoriya soatlari.",
        },
    )
    assert submitted.status_code == 200
    load = submitted.json()["load"]
    assert load["status"] == "reja"
    assert load["subjectLabel"] == "Fizika"
    assert load["weeklyHours"] == 24.0
    assert load["isOverload"] is True
    assert "contact" not in load

    pub = client.get("/api/public/panel/7AYKLM").json()
    assert any(r["teacherName"] == "Sardor" for r in pub["loads"])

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
            "name": "12-son yuklama",
            "school": "12-son maktab",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    panel_id = created.json()["panel"]["id"]
    panel_code = created.json()["panel"]["code"]
    assert created.json()["panel"]["term"] == "2025–2026"

    entry = client.post(
        "/api/loads",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "Y-21/26",
            "teacherName": "Kamola",
            "subject": "kimyo",
            "className": "11-A",
            "weeklyHours": 18,
            "stavkaHours": 18,
            "status": "reja",
            "contact": "kamola@maktab.uz",
            "note": "To‘liq stavka kimyo.",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["load"]["id"]
    assert entry.json()["load"]["number"] == "Y-21/26"
    assert entry.json()["load"]["subjectLabel"] == "Kimyo"
    assert entry.json()["load"]["isBalanced"] is True
    assert entry.json()["load"]["loadPct"] == 100.0

    dup = client.post(
        "/api/loads",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "Y-21/26",
            "teacherName": "Boshqa",
            "subject": "tarix",
            "className": "8-A",
            "weeklyHours": 12,
            "stavkaHours": 18,
            "contact": "+998901234567",
            "note": "Takroriy raqam tekshiruvi.",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/loads",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "Y-22/26",
            "teacherName": "Test",
            "subject": "astronomiya",
            "className": "9-A",
            "weeklyHours": 10,
            "stavkaHours": 18,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri fan tekshiruvi.",
        },
    )
    assert bad.status_code == 400

    bad_hours = client.post(
        "/api/loads",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "Y-23/26",
            "teacherName": "Test",
            "subject": "matematika",
            "className": "7-A",
            "weeklyHours": 99,
            "stavkaHours": 18,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri soat.",
        },
    )
    assert bad_hours.status_code == 422

    toggled = client.patch(
        f"/api/loads/{entry_id}/status",
        headers=headers,
        json={"status": "tasdiqlangan", "action": "Direktor o‘rinbosari tasdiqladi."},
    )
    assert toggled.status_code == 200
    assert toggled.json()["load"]["status"] == "tasdiqlangan"
    assert toggled.json()["load"]["hasAction"] is True
    assert toggled.json()["load"]["isApproved"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Madina"
    assert board_view["panels"][0]["loadsCount"] == 1
    assert board_view["panels"][0]["statusCounts"]["tasdiqlangan"] == 1
    assert board_view["panels"][0]["totalHours"] == 18.0
    assert board_view["panels"][0]["loads"][0]["contact"] == "kamola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["staffName"] == "Madina"
    assert body["statusCounts"]["tasdiqlangan"] == 1
    assert body["loads"][0]["teacherName"] == "Kamola"
    assert "contact" not in body["loads"][0]

    deleted = client.delete(f"/api/loads/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/panel/{panel_code}")
    assert pub3.json()["loadsCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_loads_require_auth() -> None:
    res = client.post(
        "/api/loads",
        json={
            "panelId": "x",
            "teacherName": "Test",
            "subject": "matematika",
            "className": "7-A",
            "weeklyHours": 18,
            "stavkaHours": 18,
            "contact": "+998901234567",
            "note": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
