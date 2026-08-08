# AMALIYOT — O‘quv amaliyoti paneli

Korxona, maktab va mentorlar o‘rtasidagi amaliyot joylashuvlarini bitta panelda yuritish.

KASB dan farqi: kasbiy yo‘nalish katalogi emas — amaliyot joyi va kunlik oqim. MENTOR dan farqi: umumiy mentorlik emas — tashkilotdagi amaliyot. LOYIHA dan farqi: ichki loyiha emas — tashqi amaliyot. BITIRUV dan farqi: bitiruv marosimi emas — amaliyot bosqichlari. TADQIQOT dan farqi: ilmiy tadqiqot emas — ishlab chiqarish/pedagogik amaliyot.

## Ishga tushirish

```bash
python amaliyot/start.py
```

Web: http://localhost:24400  
Demo panel kodi: **7AAMAL**

## Testlar

```bash
python -m pytest amaliyot/server/tests -q
```

## Imkoniyatlar

- Koordinator/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, foydalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: kuzatuv, ishlab_chiqarish, pedagogik, laboratoriya, ofis, xizmat, boshqa
- Rol: amaliyotchi, rahbar, tashkilot_vakili, mentor, koordinator, oqituvchi, boshqa
- Ritm: bir_haftalik, ikki_haftalik, oylik, choraklik, yozgi, bitiruv_oldi, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
