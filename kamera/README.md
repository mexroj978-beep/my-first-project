# KAMERA — Maktab kuzatuv so‘rovlari

Xavfsizlik operatori kamera zonasi bo‘yicha yozuv/ko‘rish so‘rovlarini qayd etadi; ota-ona va ma’muriyat maktab kodi orqali holatni ko‘radi.

## Ishga tushirish

```bash
python kamera/start.py
```

Web: http://localhost:16400  
Demo punkt kodi: **7AKAMR**

## Testlar

```bash
python -m pytest kamera/server/tests -q
```

## Imkoniyatlar

- Operator ro‘yxatdan o‘tishi va kamera punktini yaratishi
- So‘rov qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — so‘rovlar ro‘yxati
- Zonalar: kirish, hovli, koridor, sportzal, kutubxona, tashqi
- Holat: yuborildi → ko‘rib chiqilmoqda → tasdiqlandi → yozuv berildi → yopildi / bekor
