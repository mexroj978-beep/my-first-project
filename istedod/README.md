# ISTEDOD — O‘quvchi istedod paneli

O‘quvchining istedod sohasini, isbotini, rivoj bosqichini va keyingi rivoj rejasini bitta panelda yuritish.

REFLEKSIYA dan farqi: dars xulosasi emas — istedod kartochkasi. PORTFOLIO dan farqi: umumiy yutuqlar to‘plami emas — aniqlangan istedod va rivoj yo‘li. KLUB dan farqi: to‘garak ro‘yxati emas — individual istedod kuzatuvi.

## Ishga tushirish

```bash
python istedod/start.py
```

Web: http://localhost:21400  
Demo panel kodi: **7AISTE**

## Testlar

```bash
python -m pytest istedod/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va istedod paneli yaratishi
- Ochiq kod orqali istedod yozuvi yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Istedod sohasi: sport, musiqa, san’at, fan, til, texnika, liderlik, boshqa
- Bosqich: kuzatuv, isbotlangan, rivojlanmoqda, musobaqa, mentorlik, namuna, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
