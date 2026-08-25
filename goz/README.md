# G'OZ — Maktab g‘oz/yaylov kuzatuvi jurnali

Maydon, oziq, suruv, uy, g‘ozcha va ovoz — bitta panelda.

O'RDAK dan farqi: suvli hovuz/suzish emas — ochiq yaylov, suruv qatori va baland chaqiriqlar. TOVUQ dan farqi: tovuqxona emas — katta g‘oz suruvi. BIOLOGIYA dan farqi: umumiy dars emas — kundalik yaylov kuzatuvi paneli.

## Ishga tushirish

```bash
python goz/start.py
```

Web: http://localhost:28400  
Demo panel kodi: **7AGOZ**

## Testlar

```bash
python -m pytest goz/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: maydon, oziq, suruv, uy, gozcha, ovoz, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
