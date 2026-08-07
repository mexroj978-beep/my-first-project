# ETIKA — Raqamli etika va axborot xavfsizligi

O‘quvchining maxfiylik, parol, shaxsiy ma’lumot va onlayn odob mashqlarini bitta panelda yuritish.

KRITIK dan farqi: mantiqiy da’vo–dalil zanjiri emas — raqamli xavf va etika qarorlari. MEDIA-SAVOD dan farqi: manba ishonchliligi emas — shaxsiy ma’lumot va onlayn xulq-atvor.

## Ishga tushirish

```bash
python etika/start.py
```

Web: http://localhost:22100  
Demo panel kodi: **7AETIK**

## Testlar

```bash
python -m pytest etika/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va raqamli etika paneli yaratishi
- Ochiq kod orqali mashq yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: maxfiylik, parol, shaxsiy ma’lumot, kiberxavfsizlik, onlayn odob, yolg‘on axborot, ruxsat, boshqa
- Bosqich: bilish, aniqlash, baholash, himoya, baham, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
