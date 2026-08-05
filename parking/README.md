# PARKING — Maktab avtoturargoh

Navbatchi operator ota-ona, xodim va mehmonlar uchun joy/ruxsat so‘rovlarini qayd etadi; ma’muriyat maktab kodi orqali holatni ko‘radi.

## Ishga tushirish

```bash
python parking/start.py
```

Web: http://localhost:16500  
Demo punkt kodi: **7APARK**

## Testlar

```bash
python -m pytest parking/server/tests -q
```

## Imkoniyatlar

- Operator ro‘yxatdan o‘tishi va parking punktini yaratishi
- Joy so‘rovi qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — so‘rovlar ro‘yxati
- Joy turlari: ota-ona, xodim, mehmon, avtobus, velosiped, maxsus
- Holat: kutilmoqda → joy ajratildi → kirish ruxsat → turibdi → chiqdi / bekor
