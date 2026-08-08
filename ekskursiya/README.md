# EKSKURSIYA — Maktab ekskursiyasi paneli

Sinf, maktab va fan klublari ekskursiyalarini bitta panelda rejalashtirish: joy, marshrut, ishtirokchilar va holat.

SAYOHAT dan farqi: umumiy sayohat katalogi emas — maktab ekskursiyasi oqimi. TADBIR dan farqi: umumiy tadbirlar emas — tashqi joyga chiqish. TRANSPORT / AVTOBUS dan farqi: transport jadvali emas — ekskursiya rejalashtirish. MEHMON dan farqi: tashrif buyuruvchilar emas — o‘quvchilarning chiqishi. MUZEY dan farqi: muzey katalogi emas — ekskursiya yozuvlari.

## Ishga tushirish

```bash
python ekskursiya/start.py
```

Web: http://localhost:24600  
Demo panel kodi: **7AEKSK**

## Testlar

```bash
python -m pytest ekskursiya/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, foydalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: muzey, korxona, tabiat, universitet, tarixiy, madaniy, boshqa
- Rol: ishtirokchi, rahbar, ota_ona, haydovchi, gid, oqituvchi, boshqa
- Ritm: sinfiy, parallel, maktab, fan_klubi, tanloviy, yozgi, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
