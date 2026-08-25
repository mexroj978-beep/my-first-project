# JIRAFA — Maktab jirafa/savanna kuzatuvi jurnali

Bo‘yin, dog‘, barg, ovoz, nasl va iz — bitta panelda.

FIL/SHER dan farqi: fil poda/tumshuq yoki yirtqich sher emas — uzun bo‘yinli jirafa, barg yeyishi va dog‘ naqshlari.

## Ishga tushirish

```bash
python jirafa/start.py
```

Web: http://localhost:29500  
Demo panel kodi: **7AJIR**

## Testlar

```bash
python -m pytest jirafa/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: boyin, doglar, barg, ovoz, nasl, iz, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
