# BUDJET — Maktab byudjeti

Maktab xarajat va mablag‘ rejasini yuritadi; jurnal kodi orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python budjet/start.py
```

Web: http://localhost:18000  
Demo jurnal kodi: **7ABDJT**

## Testlar

```bash
python -m pytest budjet/server/tests -q
```

## Imkoniyatlar

- Hisobchi ro‘yxatdan o‘tishi va byudjet jurnali yaratishi
- Xarajat qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/board/{code}` — byudjet satrlari
- Turlar: maosh, kommunal, ta’mir, oziq, jihoz, tadbir, transport, boshqa
- Holat: reja → tasdiq → tolovda → tolandi / kechikkan / bekor
