# FIL — Maktab fil/savanna kuzatuvi jurnali

Poda, tumshuq, suv, ovoz, nasl va iz — bitta panelda.

SHER/BURGUT dan farqi: yirtqich sher yoki qoya burguti emas — o‘txo‘r fil. TUYA dan farqi: cho‘l tuya emas — savanna fili, poda va tumshuq.

## Ishga tushirish

```bash
python fil/start.py
```

Web: http://localhost:29400  
Demo panel kodi: **7AFIL**

## Testlar

```bash
python -m pytest fil/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: poda, tumshuq, suv, ovoz, nasl, iz, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
