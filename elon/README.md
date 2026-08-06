# ELON — Maktab e'lonlari taxtasi

Ma'muriyat e'lonlarni joylaydi, auditoriya va muddatni belgilaydi; taxta kodi orqali ochiq ko'rinadi.

XABAR dan farqi: tur/auditoriya tasnifi, pin/qoralama oqimi va muddati o'tgan holat.

## Ishga tushirish

```bash
python elon/start.py
```

Web: http://localhost:18900  
Demo taxta kodi: **7AELON**

## Testlar

```bash
python -m pytest elon/server/tests -q
```

## Imkoniyatlar

- Mas'ul ro'yxatdan o'tishi va taxta yaratishi
- E'lon qo'shish / holatni yangilash / o'chirish
- Ochiq `GET /api/public/board/{code}` — e'lonlar ro'yxati
- Turlar: umumiy, darslar, tadbir, sport, ota-ona, favqulodda, boshqa
- Auditoriya: hammaga, o'quvchilar, ota-ona, o'qituvchilar, sinf, ma'muriyat, boshqa
- Holat: qoralama → e'lon qilindi → pin / yangilandi / muddati o'tgan / bekor / arxiv
