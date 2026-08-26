# DARAXT — Maktab daraxt / daraxtlar jurnali

Tana, po‘stloq, shox, balandlik va yosh — bitta panelda.

MEVA dan farqi: shakl/ta’m/pishganlik emas — daraxt tanasi, po‘stloq, shoxlar, balandlik va tur.

## Ishga tushirish

```bash
python daraxt/start.py
```

Web: http://localhost:31500  
Demo panel kodi: **7ADRX**

## Testlar

```bash
python -m pytest daraxt/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali daraxt kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: tana, postloq, shox, balandlik, yosh, tur, joy, boshqa
- Rol: kuzatuvchi, biolog, bogbon, ormonchi, fotograf, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, chizma, yozuv, sanash, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
