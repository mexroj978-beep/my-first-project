# KOMPETENSIYA — Soft-skills paneli

O‘quvchining kompetensiya sohasini, kuzatuv isbotini, rivoj bosqichini va keyingi mashq rejasini bitta panelda yuritish.

ISTEDOD dan farqi: qobiliyat/sport/san’at kartochkasi emas — soft-skills (muloqot, hamkorlik, mas’uliyat…). REFLEKSIYA dan farqi: dars xulosasi emas. PORTFOLIO dan farqi: umumiy yutuqlar to‘plami emas — aniqlangan kompetensiya va rivoj yo‘li.

## Ishga tushirish

```bash
python kompetensiya/start.py
```

Web: http://localhost:21500  
Demo panel kodi: **7AKOMP**

## Testlar

```bash
python -m pytest kompetensiya/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va kompetensiya paneli yaratishi
- Ochiq kod orqali kompetensiya yozuvi yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Kompetensiya: muloqot, hamkorlik, mas’uliyat, tanqidiy fikrlash, ijodkorlik, o‘zini boshqarish, raqamli, boshqa
- Bosqich: boshlang‘ich, rivojlanmoqda, mustahkam, mustaqil, namuna, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
