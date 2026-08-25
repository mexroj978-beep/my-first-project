# AKULA — Maktab akula / okean ov kuzatuvi jurnali

Ov, tish, suzish, suyak, hid va guruh — bitta panelda.

KIT dan farqi: fontan va qo‘shiq emas — akula ovi, tish tuzilishi, hid sezgisi va guruh harakati.

## Ishga tushirish

```bash
python akula/start.py
```

Web: http://localhost:30300  
Demo panel kodi: **7AAKU**

## Testlar

```bash
python -m pytest akula/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: ov, tish, suzish, suyak, hid, guruh, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
