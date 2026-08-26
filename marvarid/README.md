# MARVARID — Maktab marvarid / inju jurnali

Yaltiroqlik, qatlam, juft, rang va o‘lcham — bitta panelda.

CHIGANOQ dan farqi: spiral/tekstura/to‘plam emas — yaltiroqlik, qatlam, juftlashish va silliqlik.

## Ishga tushirish

```bash
python marvarid/start.py
```

Web: http://localhost:31100  
Demo panel kodi: **7AMVD**

## Testlar

```bash
python -m pytest marvarid/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: yaltiroq, qatlam, rang, olcham, silliq, joy, juft, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
