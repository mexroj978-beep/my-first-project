# LIDERLIK — O‘quvchi liderlik paneli

Sinf va maktab liderlarining tashabbuslari, maqsadlari, rollari va tadbirlarini bitta panelda yuritish.

RAHBAR dan farqi: o‘qituvchi tarbiyaviy daftari emas — o‘quvchi liderligi. JAMOA dan farqi: umumiy vazifa emas — liderlik tashabbusi. MEDIATSIYA dan farqi: nizo kelishuvi emas — tashabbus va ijro.

## Ishga tushirish

```bash
python liderlik/start.py
```

Web: http://localhost:23300  
Demo panel kodi: **7ALIDR**

## Testlar

```bash
python -m pytest liderlik/server/tests -q
```

## Imkoniyatlar

- Murabbiy (o‘qituvchi) ro‘yxatdan o‘tishi va liderlik paneli yaratishi
- Ochiq kod orqali tashabbus yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, baho (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: tashabbus, maqsad, rol, tadbir, fikr, hisobot, boshqa
- Bosqich: goya, rejalash, ijro, hisobot, baholash, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
