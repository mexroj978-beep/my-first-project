# PANDA — Maktab panda/bambuk kuzatuvi jurnali

Bambuk, panja, uyqu, ovoz, nasl va iz — bitta panelda.

ZEBRA/JIRAFA dan farqi: chiziqli zebra yoki uzun bo‘yin emas — panda, bambuk ovqati va uyqu ritmi.

## Ishga tushirish

```bash
python panda/start.py
```

Web: http://localhost:29700  
Demo panel kodi: **7APAN**

## Testlar

```bash
python -m pytest panda/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: bambuk, panja, uyqu, ovoz, nasl, iz, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
