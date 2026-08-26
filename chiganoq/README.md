# CHIGANOQ — Maktab chig‘anoq / qobiq jurnali

Shakl, rang, o‘lcham, tekstura, joy, o‘yim va to‘plam — bitta panelda.

DENGIZYULDUZ dan farqi: qo‘l/qoyatosh/harakat emas — spiral shakl, tekstura, topilgan joy va to‘plam.

## Ishga tushirish

```bash
python chiganoq/start.py
```

Web: http://localhost:31000  
Demo panel kodi: **7ACHI**

## Testlar

```bash
python -m pytest chiganoq/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: shakl, rang, olcham, tekstura, joy, oyim, toplam, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
