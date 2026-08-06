"""KPI API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from kpi.server.main import app
from kpi.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.coordinators = fresh.coordinators
    store.boards = fresh.boards
    store.kpis = fresh.kpis
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "KPI"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "davomat" in meta["domains"]
    assert "sifat_talim" in meta["domains"]
    assert "xavfsizlik" in meta["domains"]
    assert "ovqatlanish" in meta["domains"]
    assert "muloqot" in meta["domains"]
    assert "moliya" in meta["domains"]
    assert "infra" in meta["domains"]
    assert meta["directions"] == ["yuqori_yaxshi", "past_yaxshi"]
    assert meta["rags"] == ["yashil", "sariq", "qizil"]
    assert "yangi" in meta["statuses"]
    assert "kuzatilmoqda" in meta["statuses"]
    assert "maqsadga_yetdi" in meta["statuses"]
    assert "ogohlantirish" in meta["statuses"]
    assert "kritik" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoBoardCode"] == "7AKPI"
    assert meta["kpisCount"] >= 5

    pub = client.get("/api/public/board/7AKPI")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["code"] == "7AKPI"
    assert body["board"]["school"] == "1-son maktab"
    assert all(k["status"] != "arxiv" for k in body["kpis"])
    assert all("contact" not in k for k in body["kpis"])
    assert body["kpisCount"] >= 4
    assert body["greenCount"] >= 1
    assert body["redCount"] >= 1
    assert body["averageAchievement"] is not None
    assert "O‘quvchilar kunlik davomati" in [k["title"] for k in body["kpis"]]
    assert "K-01/26" in [k["number"] for k in body["kpis"]]


def test_public_submit_and_coordinator_flow() -> None:
    submitted = client.post(
        "/api/public/board/7AKPI/kpis",
        json={
            "title": "Sport zal bandligi",
            "domain": "infra",
            "direction": "yuqori_yaxshi",
            "unit": "%",
            "target": 80,
            "actual": 70,
            "period": "Mart 2026",
            "ownerName": "Sport o‘qituvchisi",
            "contact": "+998901112233",
            "note": "Yomg‘irli kunlarda zal ortiqcha band.",
        },
    )
    assert submitted.status_code == 200
    kpi = submitted.json()["kpi"]
    assert kpi["status"] == "yangi"
    assert kpi["domainLabel"] == "Infratuzilma"
    assert kpi["achievementPct"] == 87.5
    assert kpi["rag"] == "sariq"
    assert kpi["isAmber"] is True
    assert "contact" not in kpi

    pub = client.get("/api/public/board/7AKPI").json()
    assert any(k["title"] == "Sport zal bandligi" for k in pub["kpis"])

    reg = client.post(
        "/api/coordinators/register",
        json={"name": "Madina", "phone": "+998909998877"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/boards",
        headers=headers,
        json={
            "name": "12-son KPI",
            "school": "12-son maktab",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    board_id = created.json()["board"]["id"]
    board_code = created.json()["board"]["code"]
    assert created.json()["board"]["term"] == "2025–2026"

    entry = client.post(
        "/api/kpis",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "K-21/26",
            "title": "Kechikishlar soni",
            "domain": "xavfsizlik",
            "direction": "past_yaxshi",
            "unit": "marta",
            "target": 3,
            "actual": 1,
            "period": "Mart 2026",
            "status": "yangi",
            "ownerName": "Muhofaza",
            "contact": "muhofaza@maktab.uz",
            "note": "Ertalab navbatchilik yaxshilandi.",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["kpi"]["id"]
    assert entry.json()["kpi"]["number"] == "K-21/26"
    assert entry.json()["kpi"]["domainLabel"] == "Xavfsizlik"
    assert entry.json()["kpi"]["isGreen"] is True
    assert entry.json()["kpi"]["isOpen"] is True
    assert entry.json()["kpi"]["achievementPct"] == 200.0 or entry.json()["kpi"][
        "achievementPct"
    ] >= 100

    dup = client.post(
        "/api/kpis",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "K-21/26",
            "title": "Boshqa",
            "domain": "davomat",
            "direction": "yuqori_yaxshi",
            "unit": "%",
            "target": 90,
            "actual": 90,
            "period": "Mart 2026",
            "ownerName": "Test",
            "contact": "+998901234567",
            "note": "Takroriy raqam tekshiruvi uchun.",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/kpis",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "K-22/26",
            "title": "Test",
            "domain": "astronomiya",
            "direction": "yuqori_yaxshi",
            "unit": "%",
            "target": 90,
            "actual": 90,
            "period": "Mart 2026",
            "ownerName": "Test",
            "contact": "+998901234567",
            "note": "Noto‘g‘ri domen tekshiruvi.",
        },
    )
    assert bad.status_code == 400

    toggled = client.patch(
        f"/api/kpis/{entry_id}/status",
        headers=headers,
        json={
            "status": "maqsadga_yetdi",
            "action": "Navbatchilikni saqlaymiz.",
            "actual": 1,
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["kpi"]["status"] == "maqsadga_yetdi"
    assert toggled.json()["kpi"]["hasAction"] is True
    assert toggled.json()["kpi"]["isMet"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["coordinator"]["name"] == "Madina"
    assert board_view["boards"][0]["kpisCount"] == 1
    assert board_view["boards"][0]["statusCounts"]["maqsadga_yetdi"] == 1
    assert board_view["boards"][0]["kpis"][0]["contact"] == "muhofaza@maktab.uz"

    pub2 = client.get(f"/api/public/board/{board_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["board"]["coordinatorName"] == "Madina"
    assert body["statusCounts"]["maqsadga_yetdi"] == 1
    assert body["kpis"][0]["title"] == "Kechikishlar soni"
    assert "contact" not in body["kpis"][0]

    deleted = client.delete(f"/api/kpis/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/board/{board_code}")
    assert pub3.json()["kpisCount"] == 0


def test_public_board_not_found() -> None:
    res = client.get("/api/public/board/XXXXXX")
    assert res.status_code == 404


def test_kpis_require_auth() -> None:
    res = client.post(
        "/api/kpis",
        json={
            "boardId": "x",
            "title": "Test",
            "domain": "davomat",
            "direction": "yuqori_yaxshi",
            "unit": "%",
            "target": 90,
            "actual": 90,
            "period": "Mart 2026",
            "ownerName": "Test",
            "contact": "+998901234567",
            "note": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
