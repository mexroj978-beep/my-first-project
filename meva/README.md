# MEVA — Maktab meva / mevalar jurnali

Shakl, rang, ta’m, hid va pishganlik — bitta panelda.

GUL dan farqi: gulbarg/chang/novda emas — shakl, ta’m, pishganlik, o‘lcham va hosil mavsumi.

## Ishga tushirish

```bash
python meva/start.py
```

Web: http://localhost:31400  
Demo panel kodi: **7AMEV**

## Testlar

```bash
python -m pytest meva/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali meva kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: shakl, rang, tam, hid, pishgan, olcham, sezon, boshqa
- Rol: kuzatuvchi, biolog, bogbon, oshpaz, fotograf, mentor, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, degustatsiya, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
