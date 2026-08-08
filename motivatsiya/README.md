# MOTIVATSIYA — Maktab ragbat paneli

O‘quvchi, ota-ona va o‘qituvchi o‘rtasidagi maqtov, maqsad, ragbat, muvaffaqiyat va e’tirof yozuvlarini bitta panelda yuritish.

MUKOFOT dan farqi: yakuniy sovrin emas — kundalik ragbat izi. XABAR dan farqi: umumiy e’lon emas — aniq motivatsiya yozuvi. SUHBAT dan farqi: jadval emas — kuch va keyingi qadam. LIDERLIK dan farqi: rahbarlik bahosi emas — ilhom va maqsad kuzatuvi.

## Ishga tushirish

```bash
python motivatsiya/start.py
```

Web: http://localhost:23800  
Demo panel kodi: **7AMOTI**

## Testlar

```bash
python -m pytest motivatsiya/server/tests -q
```

## Imkoniyatlar

- Motivatorning ro‘yxatdan o‘tishi va ragbat paneli yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, kuch (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: maqtov, maqsad, ragbat, muvaffaqiyat, etirof, yordam_soz, boshqa
- Kimga: oquvchi, otaona, oqituvchi, sinf, jamoa, mentor, boshqa
- Ritm: bir_martalik, kunlik, haftalik, choraklik, shoshilinch, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
