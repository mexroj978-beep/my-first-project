# SHARTNOMA — Maktab shartnomalari

Maktab mehnat, ota-ona, o‘quv va xizmat shartnomalarini yuritadi; jurnal kodi orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python shartnoma/start.py
```

Web: http://localhost:17900  
Demo jurnal kodi: **7ASHRT**

## Testlar

```bash
python -m pytest shartnoma/server/tests -q
```

## Imkoniyatlar

- Kotib / yurist ro‘yxatdan o‘tishi va shartnoma jurnali yaratishi
- Shartnoma qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/board/{code}` — shartnomalar ro‘yxati
- Turlari: mehnat, ota-ona, o‘quv, ijara, xizmat, hamkorlik, boshqa
- Holat: loyiha → kelishuv → imzolandi → amalda / tugagan / bekor
