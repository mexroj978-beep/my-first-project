# BITIRUV — Bitiruv marosimlari

Ustoz bitiruv kechasi, diplom topshirish va foto sessiyalarni qayd etadi; maktab kodi orqali dastur va holat ko‘rinadi.

## Ishga tushirish

```bash
python bitiruv/start.py
```

Web: http://localhost:16800  
Demo idora kodi: **7ABITR**

## Testlar

```bash
python -m pytest bitiruv/server/tests -q
```

## Imkoniyatlar

- Ustoz ro‘yxatdan o‘tishi va bitiruv idorasini yaratishi
- Tadbir qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — tadbirlar ro‘yxati
- Turlari: marosim, diplom, foto, ota_ona, kecha, boshqa
- Holat: reja → elon → tayyorlanmoqda → otkazilmoqda → surat → yakun / bekor
