# EMPATIYA — Empatiya ko‘nikmalari paneli

O‘quvchining empatiya turi, mashq bosqichi, hissiy tushunish bahosi va takomil rejasini bitta panelda yuritish.

TINGLASH dan farqi: tinglab tushunish emas — boshqaning hissiyotini sezish va ifoda etish. TARBIYA / XULQ dan farqi: umumiy xulq jurnal emas — empatiya mashqlari yo‘li.

## Ishga tushirish

```bash
python empatiya/start.py
```

Web: http://localhost:21800  
Demo panel kodi: **7AEMPA**

## Testlar

```bash
python -m pytest empatiya/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va empatiya paneli yaratishi
- Ochiq kod orqali empatiya yozuvi yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: hikoya, vaziyat, rolli, munozara, yordam, kuzatuv, maktub, boshqa
- Bosqich: sezish, tushunish, ifoda, amal, baholangan, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
