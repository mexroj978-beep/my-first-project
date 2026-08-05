# HUJJAT — Hujjat aylanishi

Maktab idorasi buyruq, ariza, xat va bayonnomalarni bir daftarida yuritadi; kod orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python hujjat/start.py
```

Web: http://localhost:17500  
Demo hujjat kodi: **7AHUJT**

## Testlar

```bash
python -m pytest hujjat/server/tests -q
```

## Imkoniyatlar

- Kotib / idora xodimi ro‘yxatdan o‘tishi va hujjat daftarini yaratishi
- Hujjat qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — hujjatlar ro‘yxati
- Turlari: buyruq, ariza, xat, bayonnoma, bildirgi, boshqa
- Holat: qoralama → yuborildi → ko‘rildi → imzolandi → arxiv / bekor
