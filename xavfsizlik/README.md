# XAVFSIZLIK — Maktab xavfsizlik punkti

Maktab xavfsizlik xodimi hodisalarni (begona shaxs, kirish-chiqish, yongin xavfi va boshqalar) qayd etadi; ota-ona yoki ma’muriyat punkt kodi orqali holatni ko‘radi.

## Ishga tushirish

```bash
python xavfsizlik/start.py
```

Web: http://localhost:16000  
Demo punkt kodi: **7AXAVF**

## Testlar

```bash
python -m pytest xavfsizlik/server/tests -q
```

## Imkoniyatlar

- Qo‘riqchi ro‘yxatdan o‘tishi va punkt yaratishi
- Hodisa qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — punkt ro‘yxati
- Turlar: kirish-chiqish, begona shaxs, nomaqbul xulq, oyna-eshik, yongin xavfi, texnika, boshqa
- Holat: qabul qilindi → tekshirilmoqda → chora ko‘rildi → ota xabardor → yopildi / bekor
