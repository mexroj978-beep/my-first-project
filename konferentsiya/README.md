# KONFERENTSIYA — Maktab konferensiyasi paneli

Sinf va maktab ilmiy-amaliy konferensiyalarini bitta panelda yuritish: seksiyalar, ma’ruzalar, tezislar va holat.

TADQIQOT dan farqi: uzoq muddatli tadqiqot loyihasi emas — konferensiya ma’ruzalari oqimi. DEBAT / MUNOZARA dan farqi: munozara formati emas — rasmiy konferensiya seksiyasi. TADBIR dan farqi: umumiy tadbirlar emas — ilmiy-amaliy konferensiya. FAN dan farqi: fan katalogi emas — konferensiya yozuvlari. EKSKURSIYA dan farqi: tashqi chiqish emas — maktab ichidagi konferensiya.

## Ishga tushirish

```bash
python konferentsiya/start.py
```

Web: http://localhost:24700  
Demo panel kodi: **7AKONF**

## Testlar

```bash
python -m pytest konferentsiya/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, foydalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: ilmiy, amaliy, fan_yonalishi, oquvchi, oqituvchi, xalqaro, boshqa
- Rol: maruzachi, moderator, tinglovchi, hakam, tashkilotchi, ota_ona, boshqa
- Format: plenar, seksiyali, poster, onlayn, gibrid, workshop, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
