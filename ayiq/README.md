# AYIQ — Maktab ayiq kuzatuvi jurnali

Qishlov, asal, panja, oziqlanish, yugurish va in — bitta panelda.

BORI dan farqi: suruvli bo‘ri emas — yolg‘iz/oila ayiq. TULKI dan farqi: dumli yirtqich emas — qishlovchi ayiq. BIOLOGIYA dan farqi: umumiy dars emas — kundalik ayiq kuzatuvi paneli.

## Ishga tushirish

```bash
python ayiq/start.py
```

Web: http://localhost:28100  
Demo panel kodi: **7AAYI**

## Testlar

```bash
python -m pytest ayiq/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: qishlov, asal, panja, oziq, yugurish, in, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
