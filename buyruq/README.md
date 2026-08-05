# BUYRUQ — Kadrlar buyruqlari

Maktab direktor buyruqlarini yuritadi: ishga qabul, ozod etish, o‘tkazish, taqdirlash; jurnal kodi orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python buyruq/start.py
```

Web: http://localhost:17800  
Demo jurnal kodi: **7ABYRQ**

## Testlar

```bash
python -m pytest buyruq/server/tests -q
```

## Imkoniyatlar

- Kadrlar / kotib ro‘yxatdan o‘tishi va buyruq jurnali yaratishi
- Buyruq qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/board/{code}` — buyruqlar ro‘yxati
- Turlari: ishga qabul, ozod etish, o‘tkazish, taqdirlash, intizomiy, majburiyat, boshqa
- Holat: loyiha → imzolandi → e’lon → ijro / bekor
