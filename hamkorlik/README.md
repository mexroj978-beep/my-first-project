# HAMKORLIK — Maktab–oila hamkorligi paneli

Ota-ona va maktab o‘rtasidagi tadbirlar, vaxtalar, uy yordami, majburiyatlar va xayriyani bitta panelda yuritish.

OTAONA dan farqi: umumiy xabarlar emas — aniq hamkorlik harakatlari. SUHBAT dan farqi: suhbat jadvali emas — ishtirok va hissalar. MENTOR dan farqi: mentor sessiyasi emas — oila–maktab sherikligi. MADANIYAT dan farqi: sinf ichki madaniyati emas — tashqi oila hamkorligi.

## Ishga tushirish

```bash
python hamkorlik/start.py
```

Web: http://localhost:23600  
Demo panel kodi: **7AHAMK**

## Testlar

```bash
python -m pytest hamkorlik/server/tests -q
```

## Imkoniyatlar

- Koordinator (sinf rahbari) ro‘yxatdan o‘tishi va hamkorlik paneli yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, kuch (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: tadbir, vaxta, uy, majburiyat, maslahat, xayriya, boshqa
- Tomon: otaona, oqituvchi, sinf, maktab, jamoa, mahalla, boshqa
- Ritm: bir_martalik, haftalik, oylik, choraklik, yillik, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
