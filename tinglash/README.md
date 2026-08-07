# TINGLASH — Tinglash ko‘nikmalari paneli

O‘quvchining tinglash turi, mashq bosqichi, tushunish bahosi va takomil rejasini bitta panelda yuritish.

NUTQ dan farqi: nutq/notiqlik chiqishi emas — tinglash (matn, audio, dialog, diktant…). MEDIA-SAVOD dan farqi: media tahlili emas — tinglab tushunish. REFLEKSIYA dan farqi: dars xulosasi emas.

## Ishga tushirish

```bash
python tinglash/start.py
```

Web: http://localhost:21700  
Demo panel kodi: **7ATING**

## Testlar

```bash
python -m pytest tinglash/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va tinglash paneli yaratishi
- Ochiq kod orqali tinglash yozuvi yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: matn, dialog, audio, video, diktant, suhbat, podcast, boshqa
- Bosqich: birinchi, ikkinchi, tahlil, qayta, baholangan, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
