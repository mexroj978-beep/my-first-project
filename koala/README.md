# KOALA — Maktab koala/evkalipt kuzatuvi jurnali

Evkalipt, daraxt, uyqu, ovoz, nasl va iz — bitta panelda.

PANDA dan farqi: bambuk va panja emas — koala, evkalipt bargi va daraxtga chirmashish.

## Ishga tushirish

```bash
python koala/start.py
```

Web: http://localhost:29800  
Demo panel kodi: **7AKOA**

## Testlar

```bash
python -m pytest koala/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: evkalipt, daraxt, uyqu, ovoz, nasl, iz, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
