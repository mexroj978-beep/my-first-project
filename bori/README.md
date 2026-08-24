# BORI — Maktab bo‘ri kuzatuvi jurnali

Suruv, ovoz, oziqlanish, yugurish, in va ov — bitta panelda.

TULKI dan farqi: yolg‘iz tulki emas — suruvli bo‘ri. TIPRATIKAN dan farqi: tikanli sutemizuvchi emas — qutbli yirtqich. BIOLOGIYA dan farqi: umumiy dars emas — kundalik bo‘ri kuzatuvi paneli.

## Ishga tushirish

```bash
python bori/start.py
```

Web: http://localhost:28000  
Demo panel kodi: **7ABOR**

## Testlar

```bash
python -m pytest bori/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: suruv, ovoz, oziq, yugurish, in, ov, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
