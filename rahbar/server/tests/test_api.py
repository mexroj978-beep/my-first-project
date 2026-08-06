"""RAHBAR API tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from rahbar.server.main import app
from rahbar.server.store import Store, store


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
    assert res.json()["app"] == "RAHBAR"


def test_meta_and_demo_panel() -> None:
    meta = client.get("/api/meta").json()
    assert "suhbat" in meta["recordTypes"]
    assert "otaona" in meta["recordTypes"]
    assert "uy_tashrif" in meta["recordTypes"]
    assert "tarbiya" in meta["recordTypes"]
    assert "yordam" in meta["recordTypes"]
    assert "tadbir" in meta["recordTypes"]
    assert "yuqori" in meta["priorities"]
    assert "yangi" in meta["statuses"]
    assert "jarayonda" in meta["statuses"]
    assert "bajarildi" in meta["statuses"]
    assert "kuzatuvda" in meta["statuses"]
    assert "yopilgan" in meta["statuses"]
    assert "arxiv" in meta["statuses"]
    assert meta["demoPanelCode"] == "7ARHBR"
    assert meta["entriesCount"] >= 5

    pub = client.get("/api/public/panel/7ARHBR")
    assert pub.status_code == 200
    body = pub.json()
    assert body["panel"]["code"] == "7ARHBR"
    assert body["panel"]["school"] == "1-son maktab"
    assert all(r["status"] != "arxiv" for r in body["entries"])
    assert all("contact" not in r for r in body["entries"])
    assert body["recordsCount"] >= 4
    assert body["doneCount"] >= 1
    assert body["highPriorityCount"] >= 1
    assert "Davomat va uy vazifa muhokamasi" in [
        r["title"] for r in body["entries"]
    ]
    assert "RH-01/26" in [r["number"] for r in body["entries"]]


def test_public_submit_and_staff_flow() -> None:
    submitted = client.post(
        "/api/public/panel/7ARHBR/entries",
        json={
            "title": "Qo‘shimcha suhbat: sport to‘garagi",
            "recordType": "suhbat",
            "recordDate": "2026-05-10",
            "studentName": "Dilshod Normatov",
            "className": "7-A",
            "priority": "oddiy",
            "contact": "+998901112233",
            "note": "Sport to‘garagiga qiziqish va jadval.",
        },
    )
    assert submitted.status_code == 200
    entry = submitted.json()["entry"]
    assert entry["status"] == "yangi"
    assert entry["recordTypeLabel"] == "O‘quvchi suhbat"
    assert "contact" not in entry

    pub = client.get("/api/public/panel/7ARHBR").json()
    assert any(
        r["title"] == "Qo‘shimcha suhbat: sport to‘garagi" for r in pub["entries"]
    )

    reg = client.post(
        "/api/staff/register",
        json={"name": "Kamola", "phone": "+998909998877"},
    )
    assert reg.status_code == 200
    token = reg.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/api/panels",
        headers=headers,
        json={
            "name": "8-B sinf rahbar daftari",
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
            "number": "RH-21/26",
            "title": "Ota-ona uchrashuvi: baholar",
            "recordType": "otaona",
            "recordDate": "2026-05-20",
            "studentName": "Laylo Saidova",
            "className": "8-B",
            "priority": "yuqori",
            "status": "yangi",
            "contact": "kamola@maktab.uz",
            "note": "Chorak baholari va uy vazifa tartibi.",
        },
    )
    assert entry_res.status_code == 200
    entry_id = entry_res.json()["entry"]["id"]
    assert entry_res.json()["entry"]["number"] == "RH-21/26"
    assert entry_res.json()["entry"]["recordTypeLabel"] == "Ota-ona aloqa"
    assert entry_res.json()["entry"]["isHighPriority"] is True
    assert entry_res.json()["entry"]["priority"] == "yuqori"

    dup = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "RH-21/26",
            "title": "Boshqa",
            "recordType": "suhbat",
            "recordDate": "2026-06-01",
            "studentName": "Test",
            "className": "8-B",
            "priority": "past",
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
            "number": "RH-22/26",
            "title": "Noto‘g‘ri tur",
            "recordType": "sport_klubi",
            "recordDate": "2026-06-01",
            "studentName": "Test",
            "className": "8-B",
            "priority": "oddiy",
            "contact": "+998901234567",
            "note": "Noto‘g‘ri yozuv turi.",
        },
    )
    assert bad.status_code == 400

    bad_pri = client.post(
        "/api/entries",
        headers=headers,
        json={
            "panelId": panel_id,
            "number": "RH-23/26",
            "title": "Noto‘g‘ri ustuvorlik",
            "recordType": "suhbat",
            "recordDate": "2026-06-01",
            "studentName": "Test",
            "className": "8-B",
            "priority": "super",
            "contact": "+998901234567",
            "note": "Noto‘g‘ri ustuvorlik qiymati.",
        },
    )
    assert bad_pri.status_code == 400

    toggled = client.patch(
        f"/api/entries/{entry_id}/status",
        headers=headers,
        json={
            "status": "bajarildi",
            "action": "Chora: maslahat soati belgilandi.",
            "priority": "oddiy",
        },
    )
    assert toggled.status_code == 200
    assert toggled.json()["entry"]["status"] == "bajarildi"
    assert toggled.json()["entry"]["hasAction"] is True
    assert toggled.json()["entry"]["isDone"] is True
    assert toggled.json()["entry"]["priority"] == "oddiy"

    me = client.get("/api/me", headers=headers)
    assert me.status_code == 200
    board_view = me.json()
    assert board_view["staff"]["name"] == "Kamola"
    assert board_view["panels"][0]["recordsCount"] == 1
    assert board_view["panels"][0]["statusCounts"]["bajarildi"] == 1
    assert board_view["panels"][0]["doneCount"] == 1
    assert board_view["panels"][0]["entries"][0]["contact"] == "kamola@maktab.uz"

    pub2 = client.get(f"/api/public/panel/{panel_code}")
    assert pub2.status_code == 200
    body = pub2.json()
    assert body["panel"]["staffName"] == "Kamola"
    assert body["statusCounts"]["bajarildi"] == 1
    assert body["entries"][0]["title"] == "Ota-ona uchrashuvi: baholar"
    assert "contact" not in body["entries"][0]

    deleted = client.delete(f"/api/entries/{entry_id}", headers=headers)
    assert deleted.status_code == 200
    pub3 = client.get(f"/api/public/panel/{panel_code}")
    assert pub3.json()["recordsCount"] == 0


def test_public_panel_not_found() -> None:
    res = client.get("/api/public/panel/XXXXXX")
    assert res.status_code == 404


def test_entries_require_auth() -> None:
    res = client.post(
        "/api/entries",
        json={
            "panelId": "x",
            "title": "Test",
            "recordType": "suhbat",
            "recordDate": "2026-06-01",
            "studentName": "Test",
            "className": "7",
            "priority": "oddiy",
            "contact": "+998901234567",
            "note": "Avtorizatsiya tekshiruvi.",
        },
    )
    assert res.status_code == 401
