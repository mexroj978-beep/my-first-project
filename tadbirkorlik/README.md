# TADBIRKORLIK — Tadbirkorlik paneli

O‘quvchining g‘oya, bozor, mijoz, mahsulot, narx va marketing mashqlarini bitta tadbirkorlik panelida yuritish.

DIZAYN dan farqi: empatiya/prototip emas — biznes g‘oyasi va bozor sinovi. MOLIYA dan farqi: shaxsiy byudjet emas — startap va tadbirkorlik jarayoni. IQTISOD dan farqi: nazariya emas — amaliy mini-loyiha.

## Ishga tushirish

```bash
python tadbirkorlik/start.py
```

Web: http://localhost:22800  
Demo panel kodi: **7ATADB**

## Testlar

```bash
python -m pytest tadbirkorlik/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va tadbirkorlik panel yaratishi
- Ochiq kod orqali mashq yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: goya, bozor, mijoz, mahsulot, narx, marketing, moliyaviy_reja, boshqa
- Bosqich: topish, tekshirish, yasash, sotish, osish, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
