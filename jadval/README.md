# JADVAL — Maktab dars jadvali

Zavuch yoki o‘qituvchi dars, sinov, amaliy va almashtirish slotlarini qayd etadi; jadval kodi orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python jadval/start.py
```

Web: http://localhost:17100  
Demo jadval kodi: **7AJDVL**

## Testlar

```bash
python -m pytest jadval/server/tests -q
```

## Imkoniyatlar

- Zavuch ro‘yxatdan o‘tishi va jadval idorasini yaratishi
- Dars qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — darslar ro‘yxati
- Turlari: dars, sinov, amaliy, almashtirish, qoshimcha, boshqa
- Holat: reja → tasdiq → otkazilmoqda → otkazildi → ozgartirildi / bekor
