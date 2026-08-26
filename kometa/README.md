# KOMETA — Maktab kometa kuzatuvi jurnali

Uzun va qisqa davrli kometalar, quyruq, yadro, koma, yorqinlik va osmon xaritasi — bitta panelda.

SAYYORA dan farqi: sayyoralar/orbitlar emas — kometalar, quyruqlar, koma va traektoriya.

## Ishga tushirish

```bash
python kometa/start.py
```

Web: http://localhost:32600  
Demo panel kodi: **7AKOM**

## Testlar

```bash
python -m pytest kometa/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kometa kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: uzun, qisqa, quyruq, yadro, koma, yorug, xarita, boshqa
- Rol: kuzatuvchi, astronom, fizik, geograf, matematik, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, eskiz, solishtirish, yozuv, diagramma, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
