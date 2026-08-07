# ISHLANMA — Dars ishlanmalari paneli

Har bir dars uchun ishlanma turi, metod, davomiylik va kutilgan natijani bitta panelda yuritish.

TEMATIK dan farqi: choraklik mavzu ketma-ketligi emas — alohida dars ishlanmasi. MATERIAL dan farqi: resurs banki emas — dars bosqichi + metod. REJA dan farqi: jadval tasdiqi emas — ishlanma mazmuni.

## Ishga tushirish

```bash
python ishlanma/start.py
```

Web: http://localhost:21200  
Demo panel kodi: **7AISHL**

## Testlar

```bash
python -m pytest ishlanma/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va ishlanma paneli yaratishi
- Ochiq kod orqali ishlanma yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, davomiylik va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Ishlanma turi: kirish, asosiy, mustahkamlash, baholash, uy vazifa, integratsiya, boshqa
- Metod: suhbat, amaliyot, guruh, loyiha, tadqiqot, o‘yin, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / o‘tkazildi / yopiq / arxiv
