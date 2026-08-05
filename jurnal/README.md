# JURNAL — Elektron sinf jurnali

O‘qituvchi dars mavzusi, nazorat, amaliy va laboratoriya qaydlarini yozadi; jurnal kodi orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python jurnal/start.py
```

Web: http://localhost:17200  
Demo jurnal kodi: **7AJRNL**

## Testlar

```bash
python -m pytest jurnal/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va sinf jurnalini yaratishi
- Dars qaydi qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — jurnal qaydlari
- Turlari: mavzu, nazorat, amaliy, lab, uyvazifa, boshqa
- Holat: yozildi → tasdiq → tuzatildi → yopiq / bekor
