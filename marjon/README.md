# MARJON — Maktab marjon / rif jurnali

Shox, polip, rang, rif, suv, oziq va himoya — bitta panelda.

BALIQ dan farqi: suzgich/tangacha/suzish emas — shox, polip, rang pigmenti va rif joylashuvi.

## Ishga tushirish

```bash
python marjon/start.py
```

Web: http://localhost:30800  
Demo panel kodi: **7AMAR**

## Testlar

```bash
python -m pytest marjon/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: shox, polip, rang, rif, suv, oziq, himoya, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
