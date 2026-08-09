# QURBAQA — Maktab qurbaqa / amfibiya kuzatuvi jurnali

Ikra, ilvak, sakrash, kvaklash, suv va teri — bitta panelda.

ORGIMCHAK dan farqi: o‘rgimchak to‘ri emas — qurbaqa hayot sikli. AKVARIUM dan farqi: baliq/uy akvariumi emas — ochiq hovuzcha va amfibiya. BIOLOGIYA/EKOLOGIYA dan farqi: umumiy dars emas — kundalik qurbaqa kuzatuvi paneli. KAPALAK dan farqi: kapalak emas — ilvakdan sakrashgacha amfibiya jurnali.

## Ishga tushirish

```bash
python qurbaqa/start.py
```

Web: http://localhost:27500  
Demo panel kodi: **7AQBA**

## Testlar

```bash
python -m pytest qurbaqa/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: tuxum, ilvak, sakrash, ovoz, suv, teri, boshqa
- Rol: kuzatuvchi, sanovchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, xarita, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
