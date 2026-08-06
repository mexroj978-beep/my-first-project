# INKLYUZIYA — Inklyuziv ta'lim

Maxsus ehtiyojli o‘quvchilar uchun yordam rejalari, resurs xona va tutor ishlarini yuritish.

MEDKARTOCHKA dan farqi: tibbiy kartochka emas — ta’limiy qo‘llab-quvvatlash. TARBIYA dan farqi: umumiy tarbiya emas — inklyuziya. PSIxOLOG dan farqi: faqat psixologik emas — turli ehtiyojlar.

## Ishga tushirish

```bash
python inklyuziya/start.py
```

Web: http://localhost:20800  
Demo panel kodi: **7AINKL**

## Testlar

```bash
python -m pytest inklyuziya/server/tests -q
```

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi va inklyuziya paneli yaratishi
- Ochiq kod orqali yordam yozuvi (`POST /api/public/panel/{code}/entries`)
- Mas’ul holat, ustuvorlik, taraqqiyot (1–5) va xulosani yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Turlar: individual, resurs xona, tutor, moslashuv, oilaviy, boshqa
- Ehtiyoj: eshitish, ko‘rish, harakat, nutq, o‘qish, psixologik, boshqa
- Holat: yangi → rejalashtirilgan → jarayonda → baholangan / yopilgan / arxiv
