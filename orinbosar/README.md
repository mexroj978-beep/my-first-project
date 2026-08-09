# ORINBOSAR — Maktab dars o‘rinbosarligi

O‘qituvchi yo‘qligida darsni kim yopadi: sabab → belgilash → tasdiqlash → o‘tkazildi.

JADVAL dan farqi: haftalik dars jadvali emas — kunlik o‘rinbosarlik. SMENA dan farqi: smena boshqaruvi emas. TATIL/BUYRUQ dan farqi: rasmiy buyruq emas — operativ qoplash paneli. QONGIROQ dan farqi: qo‘ng‘iroq jadvali emas.

## Ishga tushirish

```bash
python orinbosar/start.py
```

Web: http://localhost:26300  
Demo panel kodi: **7AORI**

## Testlar

```bash
python -m pytest orinbosar/server/tests -q
```

## Imkoniyatlar

- Zavuch/metodist ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali o‘rinbosarlik yozuvini yuborish
- Holat, muhimlik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Sabab: kasallik, kurs, tatil, safar, tadbir, shaxsiy, boshqa
- Rol: zavuch, oqituvchi, orinbosar, sinf_rahbar, metodist, kotib, rahbar
- Qoplash: toliq_dars, birlashtirish, mustaqil, video_dars, boshqa_fan, kutubxona, boshqa
- Holat: kutilmoqda → belgilangan → tasdiqlangan / qayta / otkazildi / arxiv
