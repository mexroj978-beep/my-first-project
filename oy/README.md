# OY — Maktab oy / oy fazasi jurnali

Faza, yorug‘lik, krater, joylashuv, kechki osmon, toza osmon va tutilish — bitta panelda.

QUYOSH dan farqi: kunduzgi nur/soya emas — oy fazasi, yorug‘lik, krater va kechki osmon kuzatuvi.

## Ishga tushirish

```bash
python oy/start.py
```

Web: http://localhost:32300  
Demo panel kodi: **7AOYY**

## Testlar

```bash
python -m pytest oy/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali oy kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: faza, yoruglik, krater, joylashuv, kechki, toza, tutilish, boshqa
- Rol: kuzatuvchi, astronom, fizik, biolog, ekolog, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, eskiz, solishtirish, yozuv, diagramma, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
