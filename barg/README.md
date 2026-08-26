# BARG — Maktab barg / barglar jurnali

Shakl, tomir, chet, qalinlik va mavsum — bitta panelda.

MARVARID dan farqi: yaltiroqlik/qatlam/juft emas — barg shakli, tomirlar, chetlar, namlik va mavsum.

## Ishga tushirish

```bash
python barg/start.py
```

Web: http://localhost:31200  
Demo panel kodi: **7ABRG**

## Testlar

```bash
python -m pytest barg/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali barg kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: shakl, tomir, chet, qalinlik, namlik, joy, sezon, boshqa
- Rol: kuzatuvchi, biolog, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
