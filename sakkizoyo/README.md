# SAKKIZOYO — Maktab sakkizoyo / okean aql jurnali

Qo‘l, siyoh, yashirish, aqil, uy va oziq — bitta panelda.

MEDUZA dan farqi: qo‘ng‘iroq va paypoq emas — sakkizoyo qo‘llari, siyoh, kamuflaj va muammo yechish.

## Ishga tushirish

```bash
python sakkizoyo/start.py
```

Web: http://localhost:30500  
Demo panel kodi: **7ASAK**

## Testlar

```bash
python -m pytest sakkizoyo/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: qol, siyoh, yashirish, aqil, uy, oziq, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
