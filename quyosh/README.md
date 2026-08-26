# QUYOSH — Maktab quyosh / quyosh nuri jurnali

Nur, soya, harorat, burchak, intensivlik, kun uzunligi va fotoelektr — bitta panelda.

HAVO dan farqi: atmosfera meteo ko‘rsatkichlari emas — quyosh nuri, soya uzunligi, burchak va lux o‘lchovlari.

## Ishga tushirish

```bash
python quyosh/start.py
```

Web: http://localhost:32200  
Demo panel kodi: **7AQYS**

## Testlar

```bash
python -m pytest quyosh/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali quyosh kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: nur, soya, harorat, burchak, intensivlik, kunuzunligi, fotoelektr, boshqa
- Rol: kuzatuvchi, astronom, fizik, biolog, ekolog, mentor, sinfdosh
- Usul: kuzatuv, olchov, soyalar, foto, solishtirish, yozuv, diagramma, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
