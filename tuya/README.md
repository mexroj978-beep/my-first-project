# TUYA — Maktab tuya/cho‘l kuzatuvi jurnali

Cho‘l, oziq, karvon, qo‘ra, nasl va moyak — bitta panelda.

ESHAK dan farqi: yuk ko‘taruvchi eshak emas — cho‘l va karvon tuyasi. OT dan farqi: chavandozlik oti emas — cho‘l yo‘li va suv punkti.

## Ishga tushirish

```bash
python tuya/start.py
```

Web: http://localhost:29000  
Demo panel kodi: **7ATUY**

## Testlar

```bash
python -m pytest tuya/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: chol, oziq, karvon, qora, nasl, moyak, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
