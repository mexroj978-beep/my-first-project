# KIT — Maktab kit / chuqur okean kuzatuvi jurnali

Fontan, ovoz, suzish, chuqurlik, baliq va pod — bitta panelda.

DELFIN dan farqi: sakrash va echolokatsiya emas — kit fontani, qo‘shiq va chuqur sho‘ng‘ish.

## Ishga tushirish

```bash
python kit/start.py
```

Web: http://localhost:30200  
Demo panel kodi: **7AKIT**

## Testlar

```bash
python -m pytest kit/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: fontan, ovoz, suzish, chuqurlik, baliq, pod, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
