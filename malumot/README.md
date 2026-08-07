# MALUMOT — Ma'lumot savodxonligi

O‘quvchining statistik, jadval, grafik, manba va tadqiqot mashqlarini bitta ma’lumot savodxonligi panelida yuritish.

MEDIA-SAVOD dan farqi: media kontenti emas — raqam, jadval va manba sifatini baholash. KRITIK dan farqi: da’vo–dalil zanjiri emas — ma’lumotni topish, talqin qilish va xulosa chiqarish.

## Ishga tushirish

```bash
python malumot/start.py
```

Web: http://localhost:22400  
Demo panel kodi: **7AMALU**

## Testlar

```bash
python -m pytest malumot/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va ma’lumot paneli yaratishi
- Ochiq kod orqali mashq yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: statistik, jadval, grafik, manba, tadqiqot, bigdata, notogri_son, boshqa
- Bosqich: topish, baholash, tahlil, talqin, xulosa, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
