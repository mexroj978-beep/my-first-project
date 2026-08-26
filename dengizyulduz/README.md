# DENGIZYULDUZ — Maktab dengiz yulduzi / qoyatosh jurnali

Qo‘l, shakl, rang, tosh, suv, oziq va harakat — bitta panelda.

MARJON dan farqi: shox/polip/rif emas — qo‘l soni, shakl, qoyatosh joylashuvi va harakat.

## Ishga tushirish

```bash
python dengizyulduz/start.py
```

Web: http://localhost:30900  
Demo panel kodi: **7ADYU**

## Testlar

```bash
python -m pytest dengizyulduz/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: qol, shakl, rang, tosh, suv, oziq, harakat, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
