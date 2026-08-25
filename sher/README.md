# SHER — Maktab sher/savanna kuzatuvi jurnali

Savanna, ov, ovoz, nasl, yele va iz — bitta panelda.

KIYIK/BURGUT dan farqi: o‘rmon kiyigi yoki qoya burguti emas — savanna sheri. AYIQ/BORI dan farqi: o‘rmon yirtqichi emas — ochiq maydon podasi, ovoz va yele.

## Ishga tushirish

```bash
python sher/start.py
```

Web: http://localhost:29300  
Demo panel kodi: **7ASHE**

## Testlar

```bash
python -m pytest sher/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: savanna, ov, ovoz, nasl, yele, iz, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
