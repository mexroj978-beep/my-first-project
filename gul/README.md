# GUL — Maktab gul / gullar jurnali

Gulbarg, chang, hid, rang va novda — bitta panelda.

BARG dan farqi: shakl/tomir/chet emas — gulbarg, chang, hid, rang va novda.

## Ishga tushirish

```bash
python gul/start.py
```

Web: http://localhost:31300  
Demo panel kodi: **7AGUL**

## Testlar

```bash
python -m pytest gul/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali gul kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: gulbarg, chang, hid, rang, novda, joy, sezon, boshqa
- Rol: kuzatuvchi, biolog, bogbon, rassom, fotograf, mentor, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
