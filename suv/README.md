# SUV — Maktab suv sifati jurnali

Shaffoflik, pH, harorat, hid, rang, qattiqlik va tuzlilik — bitta panelda.

TUPROQ dan farqi: tuproq pH/namlik/tekstura emas — suv shaffofligi, harorat, hid, qattiqlik va tuzlilik.

## Ishga tushirish

```bash
python suv/start.py
```

Web: http://localhost:32000  
Demo panel kodi: **7ASUV**

## Testlar

```bash
python -m pytest suv/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali suv kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: shaffoflik, ph, harorat, hid, rang, qattiqlik, tuzlilik, boshqa
- Rol: kuzatuvchi, biolog, kimyogar, ekolog, gigiyenist, mentor, sinfdosh
- Usul: kuzatuv, olchov, namuna, foto, laboratoriya, solishtirish, yozuv, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
