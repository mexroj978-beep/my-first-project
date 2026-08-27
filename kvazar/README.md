# KVAZAR — Maktab kvazar kuzatuvi jurnali

Jet, akkresiya diski, spektr, qizil siljish, faol yadro, radio galaktika va osmon xaritasi — bitta panelda.

PULSAR dan farqi: radio impuls / davr / mayoq emas — kvazar jeti, akkresiya, spektr chiziqlari va qizil siljish.

## Ishga tushirish

```bash
python kvazar/start.py
```

Web: http://localhost:33200  
Demo panel kodi: **7AKVZ**

## Testlar

```bash
python -m pytest kvazar/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kvazar kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: jet, akkresiya, spektr, qizil_siljish, yadro, radio_galaktika, xarita, boshqa
- Rol: kuzatuvchi, astronom, fizik, radio, matematik, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, eskiz, solishtirish, yozuv, diagramma, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
