"""AUDIT API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from audit.server.main import app
from audit.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.auditors = fresh.auditors
    store.boards = fresh.boards
    store.findings = fresh.findings
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "AUDIT"


def test_meta_and_demo_board() -> None:
    meta = client.get("/api/meta").json()
    assert "moliyaviy" in meta["domains"]
    assert "xavfsizlik" in meta["domains"]
    assert "hujjat" in meta["domains"]
    assert "pedagogik" in meta["domains"]
    assert "infratuzilma" in meta["domains"]
    assert "kadr" in meta["domains"]
    assert meta["severities"] == ["past", "oddiy", "yuqori", "kritik"]
    assert "yangi" in meta["statuses"]
    assert "tekshirilmoqda" in meta["statuses"]
    assert "tasdiqlandi" in meta["statuses"]
    assert "bartaraf" in meta["statuses"]
    assert "rad_etildi" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoBoardCode"] == "7AUDIT"
    assert meta["findingsCount"] >= 5

    pub = client.get("/api/public/board/7AUDIT")
    assert pub.status_code == 200
    body = pub.json()
    assert body["board"]["code"] == "7AUDIT"
    assert body["board"]["school"] == "1-son maktab"
    assert all(f["status"] != "arxiv" for f in body["findings"])
    assert all("contact" not in f for f in body["findings"])
    assert body["findingsCount"] >= 4
    assert body["criticalCount"] >= 1
    assert body["highCount"] >= 1
    assert "Kassa kitobi kechikib to‘ldirilgan" in [f["title"] for f in body["findings"]]
    assert "A-01/26" in [f["number"] for f in body["findings"]]


def test_public_submit_and_auditor_flow() -> None:
    submitted = client.post(
        "/api/public/board/7AUDIT/findings",
        json={
            "title": "Laboratoriya eshigi yopilmaydi",
            "domain": "xavfsizlik",
            "severity": "kritik",
            "authorName": "Sardor",
            "contact": "+998901112233",
            "body": "Kimyo laboratoriyasi eshigi qulfsiz — o‘quvchilar erkin kiradi.",
        },
    )
    assert submitted.status_code == 200
    finding = submitted.json()["finding"]
    assert finding["status"] == "yangi"
    assert finding["domainLabel"] == "Xavfsizlik"
    assert finding["severity"] == "kritik"
    assert finding["isCritical"] is True
    assert "contact" not in finding

    pub = client.get("/api/public/board/7AUDIT").json()
    assert any(f["title"] == "Laboratoriya eshigi yopilmaydi" for f in pub["findings"])

    reg = client.post(
        "/api/auditors/register",
        json={"name": "Madina", "phone": "+998909998877"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/boards",
        headers=headers,
        json={
            "name": "12-son audit",
            "school": "12-son maktab",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    board_id = created.json()["board"]["id"]
    board_code = created.json()["board"]["code"]
    assert created.json()["board"]["term"] == "2025–2026"

    entry = client.post(
        "/api/findings",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "A-21/26",
            "title": "Shartnoma nusxasi yo‘q",
            "domain": "kadr",
            "severity": "yuqori",
            "status": "yangi",
            "authorName": "Kadrlar",
            "contact": "kadr@maktab.uz",
            "body": "Yangi o‘qituvchi shartnomasi papkada topilmadi.",
        },
    )
    assert entry.status_code == 200
    entry_id = entry.json()["finding"]["id"]
    assert entry.json()["finding"]["number"] == "A-21/26"
    assert entry.json()["finding"]["domainLabel"] == "Kadrlar"
    assert entry.json()["finding"]["isHigh"] is True
    assert entry.json()["finding"]["isOpen"] is True

    dup = client.post(
        "/api/findings",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "A-21/26",
            "title": "Boshqa",
            "domain": "hujjat",
            "severity": "oddiy",
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Takroriy raqam tekshiruvi uchun.",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/findings",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "A-22/26",
            "title": "Test",
            "domain": "astronomiya",
            "severity": "oddiy",
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Noto‘g‘ri domen tekshiruvi.",
        },
    )
    assert bad.status_code == 400

    bad_sev = client.post(
        "/api/findings",
        headers=headers,
        json={
            "boardId": board_id,
            "number": "A-23/26",
            "title": "Test",
            "domain": "hujjat",
            "severity": "ultra",
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Noto‘g‘ri og‘irlik.",
        },
    )
    assert bad_sev.status_code == 400

    toggled = client.patch(
        f"/api/findings/{entry_id}/status",
        headers=headers,
        json={"status": "bartaraf", "remedy": "Shartnoma nusxasi arxivga qo‘yildi."},
    )
    assert toggled.status_code == 200
    assert toggled.json()["finding"]["status"] == "bartaraf"
    assert toggled.json()["finding"]["hasRemedy"] is True
    assert toggled.json()["finding"]["isResolved"] is True

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["auditor"]["name"] == "Madina"
    assert board_view["boards"][0]["findingsCount"] == 1
    assert board_view["boards"][0]["statusCounts"]["bartaraf"] == 1
    assert board_view["boards"][0]["findings"][0]["contact"] == "kadr@maktab.uz"

    pub2 = client.get(f"/api/public/board/{board_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["board"]["auditorName"] == "Madina"
    assert body["statusCounts"]["bartaraf"] == 1
    assert body["findings"][0]["title"] == "Shartnoma nusxasi yo‘q"
    assert "contact" not in body["findings"][0]

    deleted = client.delete(f"/api/findings/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/board/{board_code}")
    assert pub3.json()["findingsCount"] == 0


def test_public_board_not_found() -> None:
    res = client.get("/api/public/board/XXXXXX")
    assert res.status_code == 404


def test_findings_require_auth() -> None:
    res = client.post(
        "/api/findings",
        json={
            "boardId": "x",
            "title": "Test",
            "domain": "hujjat",
            "severity": "oddiy",
            "authorName": "Test",
            "contact": "+998901234567",
            "body": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
