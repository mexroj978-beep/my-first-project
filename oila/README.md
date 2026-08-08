# OILA — Maktab oila paneli

Oila uchrashuvi, uy rejasi, oilaviy qiymat, uyda o‘qish, aka-uka yordami va oila–maktab kelishuvlarini bitta panelda yuritish.

OTAONA dan farqi: ommaviy xabar emas — oila birligi rejasi. HAMKORLIK dan farqi: tadbir/hissa emas — uy muhiti va oilaviy amaliyot. MULOQOT dan farqi: suhbat kanali emas — oila ichidagi reja va kelishuv. MOTIVATSIYA dan farqi: ragbat/maqtov emas — oilaviy bog‘liqlik va uy qo‘llovi.

## Ishga tushirish

```bash
python oila/start.py
```

Web: http://localhost:23900  
Demo panel kodi: **7AOILA**

## Testlar

```bash
python -m pytest oila/server/tests -q
```

## Imkoniyatlar

- Oila koordinatorining ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, bog‘liqlik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: uchrashuv, uy_rejasi, qiymat, oqish_uyida, aka_uka, kelishuv, boshqa
- Kim: ota, ona, otaona, oquvchi, aka_uka, buvi_bobo, boshqa
- Ritm: bir_martalik, kunlik, haftalik, choraklik, shoshilinch, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
