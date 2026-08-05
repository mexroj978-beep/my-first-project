# QABUL — Maktab qabulxonasi

Qabulxona operatori ota-ona, mehmon va hujjat murojaatlarini qayd etadi; ma’muriyat maktab kodi orqali navbat holatini ko‘radi.

## Ishga tushirish

```bash
python qabul/start.py
```

Web: http://localhost:16600  
Demo punkt kodi: **7AQABL**

## Testlar

```bash
python -m pytest qabul/server/tests -q
```

## Imkoniyatlar

- Operator ro‘yxatdan o‘tishi va qabul punktini yaratishi
- Murojaat qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — navbat ro‘yxati
- Turlari: ota-ona, mehmon, hujjat, yetkazuvchi, inspeksiya, boshqa
- Holat: kutilmoqda → chaqirilgan → qabulda → tugadi / kechikdi / bekor
