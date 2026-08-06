"""OLIMPIADA API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from olimpiada.server.main import app
from olimpiada.server.store import Store, store


client = TestClient(app)


def setup_function() -> None:
    fresh = Store()
    store.staff = fresh.staff
    store.panels = fresh.panels
    store.entries = fresh.entries
    store.tokens = fresh.tokens


def test_health() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["app"] == "OLIMPIADA"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "matematika" in meta["subjects"]
    assert "fizika" in meta["subjects"]
    assert "informatika" in meta["subjects"]
    assert "geografiya" in meta["subjects"]
    assert "maktab" in meta["levels"]
    assert "tuman" in meta["levels"]
    assert "viloyat" in meta["levels"]
    assert "respublika" in meta["levels"]
    assert "ariza" in meta["statuses"]
    assert "qabul" in meta["statuses"]
    assert "tayyorlov" in meta["statuses"]
    assert "ishtirok" in meta["statuses"]
    assert "golib" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7AOLMP"
    assert meta["highScore"] == 85.0
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/panel/7AOLMP")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7AOLMP"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(r["status"] != "arxiv" for r in body["entries"])
    assert all("contact" not in r for r in body["entries"])
    assert body["entriesCount"] >= 4
    assert body["winnerCount"] >= 1
    assert body["highScoreCount"] >= 1
    assert body["averageScore"] > 0
    assert "Aziza Karimova" in [r["studentName"] for r in body["entries"]]
    assert "O-01/26" in [r["number"] for r in body["entries"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7AOLMP/entries",
        json={
            "studentName": "Sardor",
            "subject": "fizika",
            "className": "10-B",
            "level": "maktab",
            "score": 0,
            "contact": "+998901112233",
            "note": "Yangi fizika arizasi.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "ariza"
    assert entry["subjectLabel"] == "Fizika"
    assert entry["levelLabel"] == "Maktab"
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7AOLMP").json()
    assert any(r["studentName"] == "Sardor" for r in pub["entries"])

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
            "name": "12-son olimpiada",
            "school": "12-son maktab",
            "term": "2025–2026",
        },
    )
    assert created.status_code == 200
    panel_id = created.json()["panel"]["id"]
    panel_code = created.json()["panel"]["code"]
    assert created.json()["panel"]["term"] == "2025–2026"

    entry_res = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "O-21/26",
            "studentName": "Kamola",
            "subject": "kimyo",
            "className": "11-A",
            "level": "tuman",
            "score": 91,
            "status": "ariza",
            "contact": "kamola@maktab.uz",
            "note": "Tuman kimyo olimpiadasi.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "O-21/26"
    assert entry_res.json()["entry"]["subjectLabel"] == "Kimyo"
    assert entry_res.json()["entry"]["isHighScore"] is True
    assert entry_res.json()["entry"]["score"] == 91.0

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "O-21/26",
            "studentName": "Boshqa",
            "subject": "tarix",
            "className": "8-A",
            "level": "maktab",
            "score": 50,
            "contact": "+998901234567",
            "note": "Takroriy raqam tekshiruvi.",
        },
    )
    assert dup.status_code == 400

    bad = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "O-22/26",
            "studentName": "Test",
            "subject": "astronomiya",
            "className": "9-A",
            "level": "maktab",
            "score": 10,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri fan tekshiruvi.",
        },
    )
    assert bad.status_code == 400

    bad_level = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "O-23/26",
            "studentName": "Test",
            "subject": "matematika",
            "className": "7-A",
            "level": "xalqaro",
            "score": 10,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri bosqich.",
        },
    )
    assert bad_level.status_code == 400

    bad_score = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "O-24/26",
            "studentName": "Test",
            "subject": "matematika",
            "className": "7-A",
            "level": "maktab",
            "score": 150,
            "contact": "+998901234567",
            "note": "Noto‘g‘ri ball.",
        },
    )
    assert bad_score.status_code == 422

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "golib",
            "action": "Tuman 1-o‘rin.",
            "score": 95,
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "golib"
    assert toggled.json()["entry"]["hasAction"] is True
    assert toggled.json()["entry"]["isWinner"] is True
    assert toggled.json()["entry"]["score"] == 95.0

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Madina"
    assert board_view["panels"][0]["entriesCount"] == 1
    assert board_view["panels"][0]["statusCounts"]["golib"] == 1
    assert board_view["panels"][0]["winnerCount"] == 1
    assert board_view["panels"][0]["entries"][0]["contact"] == "kamola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["staffName"] == "Madina"
    assert body["statusCounts"]["golib"] == 1
    assert body["entries"][0]["studentName"] == "Kamola"
    assert "contact" not in body["entries"][0]

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/panel/{panel_code}")
    assert pub3.json()["entriesCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "panelId": "x",
            "studentName": "Test",
            "subject": "matematika",
            "className": "7-A",
            "level": "maktab",
            "score": 10,
            "contact": "+998901234567",
            "note": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
