# UYUSHMA — Maktab uyushma paneli

O‘quvchi, ota-ona va o‘qituvchi uyushmasi: yig‘ilish, tashabbus, a’zolik, loyiha, xayriya va saylovlarni bitta panelda yuritish.

OILA dan farqi: oila rejasi emas — uyushma faoliyati. HAMKORLIK dan farqi: umumiy tadbir hissasi emas — uyushma a’zoligi va tashabbuslar. KENGASH dan farqi: rasmiy kengash bayoni emas — uyushma ishi va saylov. YIGILISH dan farqi: umumiy majlis emas — uyushma organining ish rejasi.

## Ishga tushirish

```bash
python uyushma/start.py
```

Web: http://localhost:24000  
Demo panel kodi: **7AUYUS**

## Testlar

```bash
python -m pytest uyushma/server/tests -q
```

## Imkoniyatlar

- Uyushma koordinatorining ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, faollik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: yigilish, tashabbus, azolik, loyiha, xayriya, saylov, boshqa
- Rol: rais, kotib, azo, oquvchi_vakil, otaona_vakil, oqituvchi, boshqa
- Ritm: bir_martalik, haftalik, oylik, choraklik, yillik, shoshilinch, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
