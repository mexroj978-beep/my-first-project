# TALIM — Maktab ta’lim reja

Fan bo‘yicha ta’lim reja bandlarini yuritadi; jurnal kodi orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python talim/start.py
```

Web: http://localhost:18100  
Demo jurnal kodi: **7ATALM**

## Testlar

```bash
python -m pytest talim/server/tests -q
```

## Imkoniyatlar

- Metodist ro‘yxatdan o‘tishi va ta’lim reja jurnali yaratishi
- Reja bandi qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/board/{code}` — reja bandlari
- Turlar: asosiy, chuqur, tanlov, to‘garak, tarbiya, amaliyot, boshqa
- Bosqich: boshlang‘ich, o‘rta, yuqori, aralash, boshqa
- Holat: loyiha → tasdiq → ijro → yakun / kechikkan / bekor
