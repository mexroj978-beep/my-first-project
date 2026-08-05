# TABEL — Xodimlar ish vaqti

Maktab o‘qituvchi va xodimlarining ish kunini, kirish–chiqish vaqtini va holatini bir tabelda yuritadi; kod orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python tabel/start.py
```

Web: http://localhost:17600  
Demo tabel kodi: **7ATABL**

## Testlar

```bash
python -m pytest tabel/server/tests -q
```

## Imkoniyatlar

- Kadrlar / mas’ul ro‘yxatdan o‘tishi va tabel yaratishi
- Ish kuni yozuvi qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/board/{code}` — ish vaqti ro‘yxati
- Turlari: dars, navbat, yigilish, maslahat, ekstra, boshqa
- Holat: reja → ishda → kechikdi → tugadi → yoq / tasdiqlandi
- Davomiylik (soat) kirish–chiqish vaqtidan hisoblanadi
