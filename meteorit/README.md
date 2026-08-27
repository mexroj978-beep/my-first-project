# METEORIT — Maktab meteorit o‘rganish jurnali

Topilma, zarb krateri, klassifikatsiya, magnit, kimyo, muzey namunasi va joy xaritasi — bitta panelda.

ASTEROID dan farqi: orbit / meteor shovi kuzatuvi emas — yerga tushgan meteoritni topish, klassifikatsiya, magnit va kimyoviy tahlil.

## Ishga tushirish

```bash
python meteorit/start.py
```

Web: http://localhost:33400  
Demo panel kodi: **7AMET**

## Testlar

```bash
python -m pytest meteorit/server/tests -q
```

## Imkoniyatlar

- Topuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali meteorit yozuvini yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: topilma, zarb_krater, klass, magnit, kimyo, muzey, xarita, boshqa
- Rol: topuvchi, geolog, kimyogar, fizik, muzeychi, mentor, sinfdosh
- Usul: qidiruv, olchov, foto, eskiz, solishtirish, yozuv, laboratoriya, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
