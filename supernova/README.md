# SUPERNOVA — Maktab supernova kuzatuvi jurnali

Tip Ia / Tip II portlashlar, yorug‘lik egri chizig‘i, spektr, qoldiq va osmon xaritasi — bitta panelda.

TUMANLIK dan farqi: gaz-chang bulutlari/nebula turlari emas — supernova portlashlari, yorug‘lik egri chizig‘i va spektr.

## Ishga tushirish

```bash
python supernova/start.py
```

Web: http://localhost:32900  
Demo panel kodi: **7ASUP**

## Testlar

```bash
python -m pytest supernova/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali supernova kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: tipia, tipii, yoruglik, spektr, qoldiq, yulduz, xarita, boshqa
- Rol: kuzatuvchi, astronom, fizik, geograf, matematik, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, eskiz, solishtirish, yozuv, diagramma, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
