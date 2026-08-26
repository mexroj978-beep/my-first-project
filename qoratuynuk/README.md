# QORATUYNUK — Maktab qora tuynuk kuzatuvi jurnali

Voqea ufqqi, akkresiya diski, gravitatsion linza, jet, faol yadro va osmon xaritasi — bitta panelda.

SUPERNOVA dan farqi: Tip Ia/II portlashlar va yorug‘lik egri chizig‘i emas — qora tuynuk ufqqi, akkresiya diski va gravitatsion linza.

## Ishga tushirish

```bash
python qoratuynuk/start.py
```

Web: http://localhost:33000  
Demo panel kodi: **7AQOR**

## Testlar

```bash
python -m pytest qoratuynuk/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali qora tuynuk kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: gorizontal, akkresiya, linza, jet, faol, yulduz, xarita, boshqa
- Rol: kuzatuvchi, astronom, fizik, geograf, matematik, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, eskiz, solishtirish, yozuv, diagramma, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
