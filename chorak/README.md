# CHORAK — Chorak hisobotlari

Sinf rahbari va o‘qituvchilar chorak yakunida fan, umumiy va tavsiya hisobotlarini yozadi; hisobot kodi orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python chorak/start.py
```

Web: http://localhost:17300  
Demo hisobot kodi: **7ACHRK**

## Testlar

```bash
python -m pytest chorak/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi / sinf rahbari ro‘yxatdan o‘tishi va chorak hisobotini yaratishi
- Hisobot qatori qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — chorak hisobotlari
- Turlari: fan, umumiy, fanlararo, otaona, tavsiya, boshqa
- Holat: qoralama → tayyor → tasdiq → tarqatildi / bekor
