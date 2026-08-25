# KIYIK — Maktab kiyik/o‘rmon kuzatuvi jurnali

O‘rmon, oziq, iz, suv, nasl va shox — bitta panelda.

TUYA dan farqi: cho‘l tuyasi emas — o‘rmon kiyigi. AYIQ dan farqi: yirik yirtqich emas — ehtiyotkor kiyik va iz kuzatuvi.

## Ishga tushirish

```bash
python kiyik/start.py
```

Web: http://localhost:29100  
Demo panel kodi: **7AKIY**

## Testlar

```bash
python -m pytest kiyik/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: ormon, oziq, iz, suv, nasl, shox, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
