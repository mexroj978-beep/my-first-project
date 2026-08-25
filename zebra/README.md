# ZEBRA — Maktab zebra/savanna kuzatuvi jurnali

Chiziq, poda, o‘t, ovoz, nasl va iz — bitta panelda.

JIRAFA/FIL dan farqi: uzun bo‘yinli jirafa yoki fil tumshug‘i emas — chiziqli zebra, poda tartibi va o‘t yeyishi.

## Ishga tushirish

```bash
python zebra/start.py
```

Web: http://localhost:29600  
Demo panel kodi: **7AZEB**

## Testlar

```bash
python -m pytest zebra/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: chiziq, poda, ot, ovoz, nasl, iz, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
