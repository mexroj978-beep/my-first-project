# TOVUQ — Maktab tovuqxona kuzatuvi jurnali

Tuxum, oziq, sayr, tovuqxona, jo‘ja va xulq — bitta panelda.

AYIQ dan farqi: qishlovchi yovvoyi ayiq emas — maktab tovuqxonasi. BORI dan farqi: yirtqich emas — parranda. BIOLOGIYA dan farqi: umumiy dars emas — kundalik tovuqxona kuzatuvi paneli.

## Ishga tushirish

```bash
python tovuq/start.py
```

Web: http://localhost:28200  
Demo panel kodi: **7ATOV**

## Testlar

```bash
python -m pytest tovuq/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: tuxum, oziq, sayr, tovuqxona, joja, xulq, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
