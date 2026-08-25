# ESHAK — Maktab eshak/yuk kuzatuvi jurnali

Yaylov, oziq, yuk, otxona, nasl va tuyoq — bitta panelda.

OT dan farqi: chavandozlik oti emas — yuk ko‘taruvchi eshak. SIGIR dan farqi: sutli sigir emas — chidamli eshak va yuk yo‘li.

## Ishga tushirish

```bash
python eshak/start.py
```

Web: http://localhost:28900  
Demo panel kodi: **7AESH**

## Testlar

```bash
python -m pytest eshak/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: yaylov, oziq, yuk, otxona, nasl, tuyoq, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
