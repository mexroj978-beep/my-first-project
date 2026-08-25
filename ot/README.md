# OT — Maktab ot/otxona kuzatuvi jurnali

Maydon, oziq, minish, otxona, to‘ychoq va taqa — bitta panelda.

SIGIR dan farqi: sutli sigir emas — ot, chavandozlik va otxona. QOY dan farqi: junli qo‘y emas — yuguruvchi ot va minish mashg‘uloti.

## Ishga tushirish

```bash
python ot/start.py
```

Web: http://localhost:28800  
Demo panel kodi: **7AOT**

## Testlar

```bash
python -m pytest ot/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: maydon, oziq, minish, otxona, toy, taqa, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
