# MUROJAAT — Maktab murojaat portali

Ota-ona va o‘quvchilar shikoyat, taklif yoki ariza yuboradi; mas’ul javob beradi va holatni kuzatadi.

ELON dan farqi: ochiq taxta o‘rniga murojaat yuborish + javob oqimi; ustuvorlik va yechim holatlari.

## Ishga tushirish

```bash
python murojaat/start.py
```

Web: http://localhost:19000  
Demo portal kodi: **7AMRJT**

## Testlar

```bash
python -m pytest murojaat/server/tests -q
```

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi va portal yaratishi
- Ochiq kod orqali murojaat yuborish (`POST /api/public/portal/{code}/tickets`)
- Mas’ul holatni yangilashi, javob yozishi, o‘chirishi
- Ochiq `GET /api/public/portal/{code}` — ochiq murojaatlar (shaxsiy kontakt yashirin)
- Turlar: shikoyat, taklif, ariza, maqtov, texnik, ovqatlanish, xavfsizlik, boshqa
- Ustuvorlik: past, oddiy, yuqori, shoshilinch
- Holat: yangi → ko‘rib chiqilmoqda → javob berildi / yechildi / rad etildi / arxiv
