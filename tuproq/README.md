# TUPROQ — Maktab tuproq tahlili jurnali

pH, namlik, tekstura, rang, organika va tuzlilik — bitta panelda.

ILDIZ dan farqi: ildiz uzunligi/shoxlanish emas — tuproq pH, namlik, tekstura, organika va tuzlilik.

## Ishga tushirish

```bash
python tuproq/start.py
```

Web: http://localhost:31900  
Demo panel kodi: **7ATPR**

## Testlar

```bash
python -m pytest tuproq/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali tuproq kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: ph, namlik, tekstura, rang, organika, tuzlilik, zichlik, boshqa
- Rol: kuzatuvchi, biolog, bogbon, kimyogar, agronom, mentor, sinfdosh
- Usul: kuzatuv, olchov, namuna, foto, laboratoriya, solishtirish, yozuv, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
