# ASALARI — Maktab asalarichilik jurnali

Uya, asal, changlatish, oziqlantirish va asalari sog‘lig‘i — bitta panelda.

AKVARIUM dan farqi: suv/baliq emas — asalari uyasi. ISSIQXONA dan farqi: o‘simlik/tuproq emas — asalari parvarishi. BIOLOGIYA dan farqi: dars mavzusi emas — kundalik asalarichilik jurnali. EKOLOGIYA dan farqi: umumiy tabiat emas — uya va asal oqimi.

## Ishga tushirish

```bash
python asalari/start.py
```

Web: http://localhost:26900  
Demo panel kodi: **7AASA**

## Testlar

```bash
python -m pytest asalari/server/tests -q
```

## Imkoniyatlar

- Asalarichi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, sog‘liq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: uya, asal, changlatish, sogliq, oziqlantirish, kuzatuv, boshqa
- Rol: asalarichi, kuzatuvchi, texnik, yozuvchi, mentor, rahbar, sinfdosh
- Usul: kunlik, haftalik, mavsumiy, qolda, navbatchilik, yigim, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
