# SAYYORA — Maktab sayyora / sayyoralar jurnali

Ichki va tashqi sayyoralar, gaz gigantlari, tosh sayyoralar, Yer, faza va quyosh tizimi xaritasi — bitta panelda.

YULDUZ dan farqi: burj/meteor emas — sayyoralar, orbitlar, fazalar va quyosh tizimi.

## Ishga tushirish

```bash
python sayyora/start.py
```

Web: http://localhost:32500  
Demo panel kodi: **7ASAY**

## Testlar

```bash
python -m pytest sayyora/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali sayyora kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: ichki, tashqi, gaz, tosh, uy, faza, xarita, boshqa
- Rol: kuzatuvchi, astronom, fizik, geograf, matematik, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, eskiz, solishtirish, yozuv, diagramma, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
