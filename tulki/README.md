# TULKI — Maktab tulki kuzatuvi jurnali

Dum, oziqlanish, yugurish, in, ov va xulq — bitta panelda.

TIPRATIKAN dan farqi: tikanli sutemizuvchi emas — dumli yirtqich tulki. QUYON dan farqi: junli kemiruvchi emas — ovchi yirtqich. BIOLOGIYA dan farqi: umumiy dars emas — kundalik tulki kuzatuvi paneli.

## Ishga tushirish

```bash
python tulki/start.py
```

Web: http://localhost:27900  
Demo panel kodi: **7ATUL**

## Testlar

```bash
python -m pytest tulki/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: dum, oziq, yugurish, in, ov, xulq, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
