# NUTQ — Nutq va notiqlik paneli

O‘quvchining nutq janri, tayyorgarlik bosqichi, chiqish bahosi va takomil rejasini bitta panelda yuritish.

KOMPETENSIYA dan farqi: soft-skills kuzatuvi emas — nutq/notiqlik (monolog, debat, taqdimot…). DEBAT dan farqi: musobaqa ballari emas — individual nutq yo‘li. REFLEKSIYA dan farqi: dars xulosasi emas.

## Ishga tushirish

```bash
python nutq/start.py
```

Web: http://localhost:21600  
Demo panel kodi: **7ANUTQ**

## Testlar

```bash
python -m pytest nutq/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va nutq paneli yaratishi
- Ochiq kod orqali nutq yozuvi yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Janr: monolog, dialog, debat, taqdimot, she’r, hikoya, e’lon, boshqa
- Bosqich: tayyorlov, mashq, sinov, chiqish, baholangan, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
