# KENGURU — Maktab kenguru/cho‘l kuzatuvi jurnali

Sakrash, xalta, o‘t, ovoz, nasl va iz — bitta panelda.

KOALA dan farqi: evkalipt va daraxt emas — kenguru, sakrash, xalta va cho‘l o‘ti.

## Ishga tushirish

```bash
python kenguru/start.py
```

Web: http://localhost:29900  
Demo panel kodi: **7AKEN**

## Testlar

```bash
python -m pytest kenguru/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: sakrash, xalta, ot, ovoz, nasl, iz, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
