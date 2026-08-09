# QUYON — Maktab quyon / quyoncha kuzatuvi jurnali

Jun, oziqlanish, sakrash, in, uyqu va o‘yin — bitta panelda.

TOSHBAQA dan farqi: sudralib yuruvchi emas — quyon parvarishi va sakrashi. QUSH dan farqi: qanotli emas — junli kemiruvchi. BIOLOGIYA dan farqi: umumiy dars emas — kundalik quyon kuzatuvi paneli.

## Ishga tushirish

```bash
python quyon/start.py
```

Web: http://localhost:27700  
Demo panel kodi: **7AQUY**

## Testlar

```bash
python -m pytest quyon/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: jun, oziq, sakrash, in, uyqu, oyin, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
