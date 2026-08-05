# TRANSPORT — Maktab transporti

Dispetcher marshrut, olib ketish/qaytarish va ekskursiya safarlarini qayd etadi; park kodi orqali holat ko‘rinadi.

## Ishga tushirish

```bash
python transport/start.py
```

Web: http://localhost:17000  
Demo park kodi: **7ATRSP**

## Testlar

```bash
python -m pytest transport/server/tests -q
```

## Imkoniyatlar

- Dispetcher ro‘yxatdan o‘tishi va transport parkini yaratishi
- Safar qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — safarlar ro‘yxati
- Turlari: marshrut, olib_ketish, qaytarish, ekskursiya, sport, boshqa
- Holat: reja → tayyor → yolda → yetkazildi → kechikish → yakun / bekor
