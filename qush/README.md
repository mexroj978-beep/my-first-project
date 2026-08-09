# QUSH — Maktab qush kuzatuvi jurnali

Qushcha, yirtqich, suv qushi, uy, ovoz va hisob — bitta panelda.

ASALARI/AKVARIUM dan farqi: uy hayvoni parvarishi emas — dala kuzatuvi. GERBARIY dan farqi: o‘simlik namunasi emas — qushlar. BIOLOGIYA/EKOLOGIYA dan farqi: dars mavzusi emas — kundalik ornithologiya jurnali. METEO dan farqi: ob-havo emas — qush faoliyati.

## Ishga tushirish

```bash
python qush/start.py
```

Web: http://localhost:27100  
Demo panel kodi: **7AQUSH**

## Testlar

```bash
python -m pytest qush/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: qushcha, yirtqich, suv, ko‘chmanchi, uy, oziq, boshqa
- Rol: kuzatuvchi, hisobchi, fotograf, yozuvchi, mentor, rahbar, sinfdosh
- Usul: kuzatuv, hisob, foto, yozuv, ovoz, xarita, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
