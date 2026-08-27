# PULSAR — Maktab pulsar kuzatuvi jurnali

Radio impuls, davr o‘lchovi, mayoq nuri, magnetar, juft pulsar, glitch va osmon xaritasi — bitta panelda.

QORATUYNUK dan farqi: voqea ufqqi / akkresiya diski emas — neytron yulduz impulslari, timing va radio signal.

## Ishga tushirish

```bash
python pulsar/start.py
```

Web: http://localhost:33100  
Demo panel kodi: **7APUL**

## Testlar

```bash
python -m pytest pulsar/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali pulsar kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: impuls, davr, mayoq, magnetar, juft, glitch, xarita, boshqa
- Rol: kuzatuvchi, astronom, fizik, radio, matematik, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, eskiz, solishtirish, yozuv, diagramma, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
