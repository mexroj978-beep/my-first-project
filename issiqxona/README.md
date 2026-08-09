# ISSIQXONA — Maktab issiqxona jurnali

O‘simlik parvarishi, sug‘orish va hosil kuzatuvlari — bitta panelda.

METEO dan farqi: ochiq havo stansiyasi emas — yopiq issiqxona muhiti. EKOLOGIYA dan farqi: umumiy ekologiya loyihasi emas — kundalik parvarish jurnali. BIOLOGIYA dan farqi: dars mavzusi emas — amaliy bog‘bonlik oqimi. DRON dan farqi: aerokuzatuv emas — tuproq, namlik va hosil.

## Ishga tushirish

```bash
python issiqxona/start.py
```

Web: http://localhost:26700  
Demo panel kodi: **7AISS**

## Testlar

```bash
python -m pytest issiqxona/server/tests -q
```

## Imkoniyatlar

- Bog‘bon/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, sog‘liq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: harorat, namlik, sugorish, tuproq, zararkunanda, hosil, boshqa
- Rol: bogbon, kuzatuvchi, texnik, yozuvchi, mentor, rahbar, sinfdosh
- Usul: kunlik, haftalik, sensor, qolda, navbatchilik, ekspeditsiya, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
