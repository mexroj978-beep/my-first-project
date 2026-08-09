# METEO — Maktab meteorologiya stansiyasi

Ob-havo kuzatuvlari, ishonch darajasi va sinf e’lonlari — bitta panelda.

EKOLOGIYA dan farqi: umumiy ekologiya loyihasi emas — kundalik meteo o‘lchovlari. GEOGRAFIYA dan farqi: dars mavzusi emas — stansiya jurnali. FAN dan farqi: fan tadqiqoti emas — harorat/namlik/shamol/yog‘in seriyasi. DRON dan farqi: aerokuzatuv emas — yer usti meteorologiya.

## Ishga tushirish

```bash
python meteo/start.py
```

Web: http://localhost:26600  
Demo panel kodi: **7AMET**

## Testlar

```bash
python -m pytest meteo/server/tests -q
```

## Imkoniyatlar

- Mentor/koordinator ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, ishonch darajasi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: harorat, namlik, shamol, yog‘in, bulut, atmosfera, boshqa
- Rol: kuzatuvchi, yozuvchi, tahlilchi, texnik, mentor, rahbar, sinfdosh
- Usul: stansiya, dala, avtomatik, kunlik, haftalik, ekspeditsiya, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / elon / arxiv
