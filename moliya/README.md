# MOLIYA — Moliyaviy savodxonlik

O‘quvchining byudjet, jamg‘arma, xarajat, qarz va oddiy investitsiya mashqlarini bitta moliyaviy savodxonlik panelida yuritish.

KIBER dan farqi: raqamli tahdid emas — pulni rejalash, hisoblash va qaror qilish. IQTISOD dan farqi: umumiy iqtisod nazariyasi emas — shaxsiy/oila byudjeti amaliyoti. MALUMOT dan farqi: grafik/manba tahlili emas — moliyaviy odatlar.

## Ishga tushirish

```bash
python moliya/start.py
```

Web: http://localhost:22600  
Demo panel kodi: **7AMOLI**

## Testlar

```bash
python -m pytest moliya/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va moliya panel yaratishi
- Ochiq kod orqali mashq yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: byudjet, jamgarma, xarajat, qarz, investitsiya, firibgarlik_moliya, oila_byudjeti, boshqa
- Bosqich: bilish, rejalash, hisoblash, qaror, amaliyot, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
