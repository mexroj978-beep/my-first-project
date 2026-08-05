# KENGASH — Maktab kengashi majlislari

Kotib pedagogik kengash, ota-ona kengashi va metodik majlislarni qayd etadi; maktab kodi orqali kun tartibi va bayonnoma holati ko‘rinadi.

## Ishga tushirish

```bash
python kengash/start.py
```

Web: http://localhost:16700  
Demo idora kodi: **7AKNGS**

## Testlar

```bash
python -m pytest kengash/server/tests -q
```

## Imkoniyatlar

- Kotib ro‘yxatdan o‘tishi va kengash idorasini yaratishi
- Majlis qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — majlislar ro‘yxati
- Turlari: pedkengash, ota_ona, metodik, intizom, budjet, boshqa
- Holat: reja → elon → otkazilmoqda → bayonnoma → yakun / bekor
