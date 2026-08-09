# TIPRATIKAN — Maktab tipratikan kuzatuvi jurnali

Tikanlar, oziqlanish, yugurish, in, qishki uyqu va himoya — bitta panelda.

QUYON dan farqi: junli kemiruvchi emas — tikani bor tipratikan. TOSHBAQA dan farqi: qobiqli sudralib yuruvchi emas — tikanli sutemizuvchi. BIOLOGIYA dan farqi: umumiy dars emas — kundalik tipratikan kuzatuvi paneli.

## Ishga tushirish

```bash
python tipratikan/start.py
```

Web: http://localhost:27800  
Demo panel kodi: **7ATIP**

## Testlar

```bash
python -m pytest tipratikan/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: tikan, oziq, yugurish, in, uyqu, himoya, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
