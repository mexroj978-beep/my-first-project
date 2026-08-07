# MEDIA-SAVOD — Media savodxonligi paneli

O‘quvchining media turi, tahlil bosqichi, ishonchlilik bahosi va takomil rejasini bitta panelda yuritish.

TINGLASH dan farqi: tinglab tushunish emas — media manba va xabarni tanqidiy tahlil qilish. EMPATIYA dan farqi: hissiyot mashqi emas — media savodxonligi.

## Ishga tushirish

```bash
python mediasavod/start.py
```

Web: http://localhost:21900  
Demo panel kodi: **7AMEDI**

## Testlar

```bash
python -m pytest mediasavod/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va media paneli yaratishi
- Ochiq kod orqali media tahlili yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: yangilik, reklama, video, podcast, post, mem, blog, boshqa
- Bosqich: manba, tekshirish, tahlil, taqqoslash, xulosa, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
