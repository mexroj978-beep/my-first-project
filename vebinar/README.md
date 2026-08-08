# VEBINAR — Maktab vebinar paneli

Sinf va maktab vebinarlarini bitta panelda yuritish: fan, tarbiya, ota-ona, metodika, texnologiya, kasbiy yo‘nalish — reja, e’lon, ro‘yxat, jonli efir, savol-javob va yozuv.

KONFERENTSIYA dan farqi: katta anjuman emas — onlayn vebinar seansi. TADBIR / UCHRASHUV dan farqi: umumiy tadbir yoki uchrashuv emas — efir va yozuv bosqichlari. VIDEO / PODKAST dan farqi: tayyor media emas — jonli vebinar jarayoni.

## Ishga tushirish

```bash
python vebinar/start.py
```

Web: http://localhost:25500  
Demo panel kodi: **7AVEB**

## Testlar

```bash
python -m pytest vebinar/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali vebinar yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, foydalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: fan, tarbiya, otaona, metodika, texnologiya, kasb, boshqa
- Rol: moderator, spiker, texnik, tarqatuvchi, tashkilotchi, ota_ona, boshqa
- Format: reja, elon, royxat, efir, savol, yozuv, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
