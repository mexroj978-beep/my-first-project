# TATIL — Ta’til va mehnat ta’tili

Maktab o‘qituvchi va xodimlarining ta’til arizalarini yuritadi: turi, muddati, holati; kod orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python tatil/start.py
```

Web: http://localhost:17700  
Demo ta’til kodi: **7ATATL**

## Testlar

```bash
python -m pytest tatil/server/tests -q
```

## Imkoniyatlar

- Kadrlar / mas’ul ro‘yxatdan o‘tishi va ta’til ro‘yxati yaratishi
- Ta’til arizasi qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/board/{code}` — ta’til arizalari
- Turlari: mehnat, kasallik, o‘quv, oilaviy, ijtimoiy, boshqa
- Holat: ariza → ko‘rib chiqilmoqda → tasdiqlandi / rad / bekor / tugadi
- Kunlar soni boshlanish–tugash sanasidan hisoblanadi
