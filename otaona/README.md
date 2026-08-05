# OTAONA — Ota-ona portali

Sinf rahbari maktab xabarlarini, ota-ona murojaatlari va uchrashuvlarni qayd etadi; portal kodi orqali ota-onalar holatni ko‘radi.

## Ishga tushirish

```bash
python otaona/start.py
```

Web: http://localhost:16900  
Demo portal kodi: **7AOTAO**

## Testlar

```bash
python -m pytest otaona/server/tests -q
```

## Imkoniyatlar

- Sinf rahbari ro‘yxatdan o‘tishi va portal yaratishi
- Yozuv qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — xabarlar ro‘yxati
- Turlari: xabar, murojaat, uchrashuv, ruxsat, tolov, baho, boshqa
- Holat: yangi → elon → korildi → jarayonda → javob → yopildi / bekor
