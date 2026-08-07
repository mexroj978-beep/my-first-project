# FUQARO — Raqamli fuqarolik

O‘quvchining raqamli huquq, majburiyat, ovoz, dezinformatsiya va onlayn jamiyat mashqlarini bitta panelda yuritish.

ETIKA dan farqi: maxfiylik/parol emas — fuqarolik huquqi va onlayn ishtirok. INTELLEKT dan farqi: SI prompt emas — raqamli jamiyatdagi mas’uliyat.

## Ishga tushirish

```bash
python fuqaro/start.py
```

Web: http://localhost:22300  
Demo panel kodi: **7AFUQ**

## Testlar

```bash
python -m pytest fuqaro/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va raqamli fuqarolik paneli yaratishi
- Ochiq kod orqali mashq yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: huquq, majburiyat, ovoz, dezinform, jamiyat, qonun, inklyuziya, boshqa
- Bosqich: bilish, muhokama, qaror, amal, baham, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
