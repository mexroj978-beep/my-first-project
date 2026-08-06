# ADAPTATSIYA — Yangi o‘quvchi moslashuvi

Maktabga yangi kelgan yoki boshqa maktabdan o‘tgan o‘quvchilar uchun tanishuv, mentor, sinfdosh juftlik va fan yetkazib olish rejalari.

INKLYUZIYA dan farqi: maxsus ehtiyoj emas — yangi o‘quvchi moslashuvi. TARBIYA dan farqi: intizom emas — adaptatsiya. KUZATUV dan farqi: dars kuzatuvi emas.

## Ishga tushirish

```bash
python adaptatsiya/start.py
```

Web: http://localhost:20900  
Demo panel kodi: **7AADPT**

## Testlar

```bash
python -m pytest adaptatsiya/server/tests -q
```

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi va adaptatsiya paneli yaratishi
- Ochiq kod orqali moslashuv yozuvi (`POST /api/public/panel/{code}/entries`)
- Mas’ul holat, ustuvorlik, taraqqiyot (1–5) va xulosani yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Turlar: tanishuv, mentor, sinfdosh, oilaviy, fan, boshqa
- Yo‘nalish: ijtimoiy, akademik, til, emotsional, tartib, boshqa
- Holat: yangi → rejalashtirilgan → jarayonda → baholangan / yopilgan / arxiv
