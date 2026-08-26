# HAVO — Maktab havo sifati jurnali

Harorat, namlik, shamol, chang, hid, bosim va yog‘ingarchilik — bitta panelda.

SUV dan farqi: suv shaffofligi/pH/qattiqlik emas — havo harorati, namlik, shamol, chang (PM) va atmosfera bosimi.

## Ishga tushirish

```bash
python havo/start.py
```

Web: http://localhost:32100  
Demo panel kodi: **7AHAV**

## Testlar

```bash
python -m pytest havo/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali havo kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: harorat, namlik, shamol, chang, hid, bosim, yogingarchilik, boshqa
- Rol: kuzatuvchi, meteorolog, biolog, ekolog, gigiyenist, mentor, sinfdosh
- Usul: kuzatuv, olchov, stansiya, foto, solishtirish, yozuv, xarita, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
