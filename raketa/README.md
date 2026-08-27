# RAKETA — Maktab model raketa jurnali

Model yig‘ish, dvigatel sinovi, uchirish va parashyut qutqarish — bitta panelda.

SPUTNIK dan farqi: sun'iy yo‘ldosh pass / radio aloqa emas — maktab model raketa klubi (konstruktsiya, sinov, uchirish, xavfsizlik).

## Ishga tushirish

```bash
python raketa/start.py
```

Web: http://localhost:33800  
Demo panel kodi: **7ARAK**

## Testlar

```bash
python -m pytest raketa/server/tests -q
```

## Imkoniyatlar

- Operator/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali uchirish / sinov yozuvini yuborish
- Holat, sifat bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: model, dvigatel, barqarorlik, uchish, qutqarish, trajektoriya, xavfsizlik, boshqa
- Rol: konstruktor, uchuvchi, texnik, fizik, matematik, mentor, sinfdosh
- Usul: loyiha, yigish, sinov, uchirish, olchash, tahlil, hisobot, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
