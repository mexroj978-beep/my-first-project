# ILDIZ — Maktab ildiz / ildiz tizimi jurnali

Uzunlik, shoxlanish, diametr, rang, namlik va tuproq — bitta panelda.

NOVDA dan farqi: novda balandligi/poya/barg emas — ildiz uzunligi, shoxlanish, diametr, namlik va tuproq.

## Ishga tushirish

```bash
python ildiz/start.py
```

Web: http://localhost:31800  
Demo panel kodi: **7AILD**

## Testlar

```bash
python -m pytest ildiz/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali ildiz kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: uzunlik, shoxlanish, diametr, rang, namlik, tuproq, zarar, boshqa
- Rol: kuzatuvchi, biolog, bogbon, agronom, fotograf, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, chizma, yuvish, ekish, yozuv, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
