# MONITORING — Maktab tizimlari monitoringi

Turniket, kamera, internet va boshqa maktab tizimlaridagi hodisalarni bitta jurnalda kuzatadi; jurnal kodi orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python monitoring/start.py
```

Web: http://localhost:18600  
Demo jurnal kodi: **7AMNTR**

## Testlar

```bash
python -m pytest monitoring/server/tests -q
```

## Imkoniyatlar

- Operator ro‘yxatdan o‘tishi va monitoring jurnal yaratishi
- Hodisa yozuvi qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/board/{code}` — hodisalar ro‘yxati
- Turlar: turniket, kamera, internet, oshxona, transport, energiya, boshqa
- Daraja: kritikal, yuqori, o‘rta, past, axborot
- Holat: ochiq → kuzatuv → tekshiruv → bartaraf → yopiq / arxiv / bekor
