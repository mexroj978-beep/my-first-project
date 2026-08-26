# TUMANLIK — Maktab tumanlik (nebula) kuzatuvi jurnali

Emissiya, refleksiya, qorong‘u va sayyoraviy tumanliklar, supernova qoldig‘i, yorqinlik va osmon xaritasi — bitta panelda.

GALAKTIKA dan farqi: galaktika turlari/spiral quchoqlar emas — tumanlik (nebula) turlari, gaz-chang bulutlari va rang.

## Ishga tushirish

```bash
python tumanlik/start.py
```

Web: http://localhost:32800  
Demo panel kodi: **7ATUM**

## Testlar

```bash
python -m pytest tumanlik/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali tumanlik kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: emissiya, refleksiya, qorongu, sayyoraviy, qoldiq, yorug, xarita, boshqa
- Rol: kuzatuvchi, astronom, fizik, geograf, matematik, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, eskiz, solishtirish, yozuv, diagramma, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
