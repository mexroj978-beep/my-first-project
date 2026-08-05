# PORTFOLIO — O‘quvchi portfolio

Loyiha, sertifikat, ijodiy ish va yutuqlarni bitta portfolioda yuritadi; jurnal kodi orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python portfolio/start.py
```

Web: http://localhost:18400  
Demo jurnal kodi: **7APORT**

## Testlar

```bash
python -m pytest portfolio/server/tests -q
```

## Imkoniyatlar

- Mentor ro‘yxatdan o‘tishi va portfolio jurnal yaratishi
- Portfolio yozuvi qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/board/{code}` — portfolio yozuvlari
- Turlar: loyiha, sertifikat, ijod, tadqiqot, sport, ijtimoiy, boshqa
- Yo‘nalish: fan, san’at, texnika, sport, til, liderlik, umumiy
- Holat: qoralama → yig‘ish → tahrir → tasdiq → nashr / arxiv / bekor
