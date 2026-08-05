# HISOBOT — Maktab hisobotlari

Davomat, baho, kadr va moliyaviy hisobotlarni bitta jurnaldа yuritadi; jurnal kodi orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python hisobot/start.py
```

Web: http://localhost:18500  
Demo jurnal kodi: **7AHSBT**

## Testlar

```bash
python -m pytest hisobot/server/tests -q
```

## Imkoniyatlar

- Analitik ro‘yxatdan o‘tishi va hisobot jurnal yaratishi
- Hisobot yozuvi qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/board/{code}` — hisobotlar ro‘yxati
- Turlar: davomat, baho, kadr, moliyaviy, otaona, fan, boshqa
- Davr: kunlik, haftalik, oylik, chorak, yillik, maxsus, umumiy
- Holat: reja → yig‘ish → tahlil → tekshiruv → tasdiq → yuborilgan / arxiv
