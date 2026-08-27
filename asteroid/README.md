# ASTEROID — Maktab asteroid kuzatuvi jurnali

Orbita, krater, quyosh nuri, meteor shovi, juft asteroid, mineral va osmon xaritasi — bitta panelda.

KVAZAR dan farqi: jet / akkresiya / spektr emas — asteroid orbitasi, krater, meteor shovi va mineral tarkib.

## Ishga tushirish

```bash
python asteroid/start.py
```

Web: http://localhost:33300  
Demo panel kodi: **7AAST**

## Testlar

```bash
python -m pytest asteroid/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali asteroid kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: orbit, krater, quyosh_nur, meteorshov, juftlik, mineral, xarita, boshqa
- Rol: kuzatuvchi, astronom, fizik, geolog, matematik, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, eskiz, solishtirish, yozuv, diagramma, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
