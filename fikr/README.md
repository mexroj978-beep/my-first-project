# FIKR — Ota-ona fikr paneli

Ota-onalar maktabni boshqalarga tavsiya qilish balli (NPS 0–10) va mavzu bo‘yicha fikr yuboradi; mas’ul javob beradi va NPS indeksini kuzatadi.

SIFAT dan farqi: xizmat yo‘nalishi + 1–5 ball o‘rniga tavsiya (NPS), segment (tanqidchi / neytral / tarafdor) va o‘rtacha NPS indeksi.

## Ishga tushirish

```bash
python fikr/start.py
```

Web: http://localhost:19300  
Demo panel kodi: **7AFIKR**

## Testlar

```bash
python -m pytest fikr/server/tests -q
```

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi va fikr paneli yaratishi
- Ochiq kod orqali fikr yuborish (`POST /api/public/board/{code}/feedbacks`)
- Mas’ul holatni yangilashi, javob yozishi, o‘chirishi
- Ochiq `GET /api/public/board/{code}` — ochiq fikrlar (shaxsiy kontakt yashirin)
- Mavzular: dars, muloqot, xavfsizlik, ovqat, sport, tartib, tolov, boshqa
- NPS ball: 0–10 (tanqidchi 0–6, neytral 7–8, tarafdor 9–10)
- Holat: yangi → ko‘rib chiqilmoqda → javob berildi / yopildi / rad etildi / arxiv
