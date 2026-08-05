# OSHXONA — Maktab oshxonasi menyusi

Oshxona mudiri kunlik nonushta, tushlik va dietik taomlarni e’lon qiladi; ota-ona maktab kodi orqali bugungi menyuni ko‘radi.

## Ishga tushirish

```bash
python oshxona/start.py
```

Web: http://localhost:16300  
Demo oshxona kodi: **7AOSHX**

## Testlar

```bash
python -m pytest oshxona/server/tests -q
```

## Imkoniyatlar

- Oshxona mudiri ro‘yxatdan o‘tishi va oshxona yaratishi
- Taom yozuvi qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — menyu ro‘yxati
- Turlar: nonushta, tushlik, kechki, dietik, bayram, buffet
- Holat: rejalashtirilgan → e’lon qilindi → tayyorlanmoqda → berilmoqda → tugadi / bekor
