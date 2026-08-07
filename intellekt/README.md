# INTELLEKT — Sun’iy intellekt savodxonligi

O‘quvchining prompt, AI javobini baholash, xato topish va fakt tekshirish mashqlarini bitta panelda yuritish.

ETIKA dan farqi: maxfiylik/parol emas — SI bilan ishlash madaniyati. KRITIK dan farqi: umumiy mantiq emas — AI javobini tanqidiy o‘qish.

## Ishga tushirish

```bash
python intellekt/start.py
```

Web: http://localhost:22200  
Demo panel kodi: **7AINTE**

## Testlar

```bash
python -m pytest intellekt/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va SI savodxonligi paneli yaratishi
- Ochiq kod orqali mashq yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: prompt, baholash, xato, plagiat, SI etika, ijod, fakt, boshqa
- Bosqich: savol, prompt, tahlil, tekshiruv, yaxshilash, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
