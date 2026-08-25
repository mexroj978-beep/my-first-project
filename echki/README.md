# ECHKI — Maktab echki/tog‘ kuzatuvi jurnali

Yaylov, oziq, sut, uy, echicha va shox — bitta panelda.

G'OZ dan farqi: ochiq g‘oz suruvi/V-qator emas — qoya yaylovi, sog‘im va shox xulqi. O'RDAK dan farqi: suvli hovuz emas — quruq tog‘ yonbag‘ri. TOVUQ dan farqi: tovuqxona emas — echki qo‘rasi va sut jurnali.

## Ishga tushirish

```bash
python echki/start.py
```

Web: http://localhost:28500  
Demo panel kodi: **7AECH**

## Testlar

```bash
python -m pytest echki/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: yaylov, oziq, sut, uy, echicha, shox, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
