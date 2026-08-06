# PROTOKOL — Maktab yig‘ilish protokollari

Pedagogik kengash, metodbirlashma va boshqa yig‘ilishlarning protokolini yuritish: kun tartibi, qarorlar, rais/kotib va ijro holati.

KENGASH dan farqi: a’zolar ro‘yxati emas — har bir yig‘ilishning rasmiy bayonnomasi. BUYRUQ dan farqi: buyruq emas, yig‘ilish qarorlari va ijrosi.

## Ishga tushirish

```bash
python protokol/start.py
```

Web: http://localhost:19700  
Demo panel kodi: **7APRKL**

## Testlar

```bash
python -m pytest protokol/server/tests -q
```

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi va protokol paneli yaratishi
- Ochiq kod orqali protokol loyihasi yuborish (`POST /api/public/panel/{code}/entries`)
- Mas’ul holatni yangilashi, qarorlar sonini tuzatishi, o‘chirishi
- Ochiq `GET /api/public/panel/{code}` — ochiq protokollar (aloqa yashirin)
- Yig‘ilish turlari: pedagogik kengash, metodbirlashma, ota-ona, direktorat, xavfsizlik, sinf yig‘ilishi, boshqa
- Holat: loyiha → tasdiqlashda → tasdiqlangan → ijro → yopilgan / arxiv
- Metrikalar: jami, loyiha, tasdiqlangan, ijroda, qarorlar yig‘indisi
