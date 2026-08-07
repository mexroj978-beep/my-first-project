# KRITIK — Kritikk fikrlash paneli

O‘quvchining da’vo, dalil, faraz va xulosa tahlilini bitta panelda yuritish.

MEDIA-SAVOD dan farqi: media manbasini tekshirish emas — fikr zanjirini (da’vo → dalil → xulosa) tahlil qilish. EMPATIYA dan farqi: hissiyot mashqi emas — mantiqiy baholash.

## Ishga tushirish

```bash
python kritik/start.py
```

Web: http://localhost:22000  
Demo panel kodi: **7AKRIT**

## Testlar

```bash
python -m pytest kritik/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va kritikk fikrlash paneli yaratishi
- Ochiq kod orqali mashq yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: da’vo, savol, dalil, faraz, munozara, case, mantiq, boshqa
- Bosqich: aniqlash, savollash, dalillash, baholash, xulosa, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
