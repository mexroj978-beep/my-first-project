# URUG — Maktab urug‘ / unish jurnali

Shakl, qobiq, unish, ildiz va bargcha — bitta panelda.

DARAXT dan farqi: tana/po‘stloq/shox emas — urug‘ shakli, unish, ildizcha, namlik va tuproq.

## Ishga tushirish

```bash
python urug/start.py
```

Web: http://localhost:31600  
Demo panel kodi: **7AURG**

## Testlar

```bash
python -m pytest urug/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali urug‘ kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: shakl, qobiq, unish, ildiz, bargcha, namlik, tuproq, boshqa
- Rol: kuzatuvchi, biolog, bogbon, agronom, fotograf, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, chizma, yozuv, sanash, ekish, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
