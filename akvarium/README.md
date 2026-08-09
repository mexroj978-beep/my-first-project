# AKVARIUM — Maktab akvarium jurnali

Suv harorati, pH, filtr, oziqlantirish va baliq kuzatuvlari — bitta panelda.

ISSIQXONA dan farqi: o‘simlik/tuproq emas — suv muhiti va baliq parvarishi. BIOLOGIYA dan farqi: dars mavzusi emas — kundalik akvarium jurnali. LABORATORIYA dan farqi: umumiy tajriba emas — bak sog‘lig‘i oqimi. METEO dan farqi: ochiq havo emas — yopiq suv baklari.

## Ishga tushirish

```bash
python akvarium/start.py
```

Web: http://localhost:26800  
Demo panel kodi: **7AAKV**

## Testlar

```bash
python -m pytest akvarium/server/tests -q
```

## Imkoniyatlar

- Akvariumchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, sog‘liq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: harorat, ph, filtr, oziqlantirish, baliq, suv, boshqa
- Rol: akvariumchi, kuzatuvchi, texnik, yozuvchi, mentor, rahbar, sinfdosh
- Usul: kunlik, haftalik, sensor, qolda, navbatchilik, tozalash, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
