# DAVOMAT — Batafsil elektron davomat

Dars soatlari, turniket kirishlari va tadbir ishtirokini bitta jurnalda qayd etadi; jurnal kodi orqali ochiq ko‘rinadi.

YOQLAMA dan farqi: soatlik yozuvlar, turlar (dars/turniket/tadbir/…) va kengaytirilgan holatlar.

## Ishga tushirish

```bash
python davomat/start.py
```

Web: http://localhost:18700  
Demo jurnal kodi: **7ADVMT**

## Testlar

```bash
python -m pytest davomat/server/tests -q
```

## Imkoniyatlar

- Davomatchi ro‘yxatdan o‘tishi va jurnal yaratishi
- Davomat yozuvi qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/board/{code}` — yozuvlar ro‘yxati
- Turlar: dars, turniket, tadbir, ekskursiya, sport, amaliyot, boshqa
- Soat: 1–6 soat yoki kunlik
- Holat: keldi → kechikdi → sababli / sababsiz → chiqib ketdi → tasdiqlandi / arxiv
