# KUZATUV — Dars kuzatuvi

Metodist va rahbarlar dars kuzatuvini rejalashtiradi, o‘tkazadi va 1–5 baho bilan yopadi.

NAZORAT dan farqi: umumiy nazorat emas — aniq dars kuzatuvi (ochiq dars, mentorlik, integratsiya). METODBIR dan farqi: metodbirlashma bayonnomasi emas. RAHBAR dan farqi: sinf rahbar daftari emas.

## Ishga tushirish

```bash
python kuzatuv/start.py
```

Web: http://localhost:20700  
Demo panel kodi: **7AKUZV**

## Testlar

```bash
python -m pytest kuzatuv/server/tests -q
```

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi va kuzatuv paneli yaratishi
- Ochiq kod orqali kuzatuv yozuvi (`POST /api/public/panel/{code}/entries`)
- Mas’ul holat, ustuvorlik, baho va xulosani yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Turlar: ochiq dars, oddiy, integratsiya, nazorat, mentorlik, boshqa
- Holat: yangi → rejalashtirilgan → o‘tkazilgan → baholangan / yopilgan / arxiv
- Ustuvorlik: past / oddiy / yuqori; baho: 1–5
