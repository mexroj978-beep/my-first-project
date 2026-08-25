# QOY — Maktab qo‘y/jun kuzatuvi jurnali

Yaylov, oziq, jun, uy, qo‘zichoq va suruv — bitta panelda.

ECHKI dan farqi: qoya/tog‘ echkisi emas — o‘tloq qo‘yi, jun qirqish va suruv xulqi. G'OZ dan farqi: g‘oz suruvi emas — junli podа va qo‘zichoq.

## Ishga tushirish

```bash
python qoy/start.py
```

Web: http://localhost:28600  
Demo panel kodi: **7AQOY**

## Testlar

```bash
python -m pytest qoy/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: yaylov, oziq, jun, uy, qozichoq, suruv, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
