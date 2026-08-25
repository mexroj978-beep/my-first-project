# BURGUT — Maktab burgut/qoya kuzatuvi jurnali

Qoya, ov, uchish, in, nasl va qanot — bitta panelda.

KIYIK dan farqi: o‘rmon kiyigi emas — qoya burguti. QUSH dan farqi: oddiy qush emas — yirtqich burgut, ov va uchish.

## Ishga tushirish

```bash
python burgut/start.py
```

Web: http://localhost:29200  
Demo panel kodi: **7ABUR**

## Testlar

```bash
python -m pytest burgut/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: qoya, ov, uchish, in, nasl, qanot, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
