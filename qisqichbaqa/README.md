# QISQICHBAQA — Maktab qisqichbaqa / qirg‘oq jurnali

Qisqich, qobiq, yurish, qum, oziq va himoya — bitta panelda.

SAKKIZOYO dan farqi: qo‘l/siyoh/kamuflaj emas — qisqich, qobiq, yon yurish va qum uyi.

## Ishga tushirish

```bash
python qisqichbaqa/start.py
```

Web: http://localhost:30600  
Demo panel kodi: **7AQIS**

## Testlar

```bash
python -m pytest qisqichbaqa/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: qisqich, qobiq, yurish, qum, oziq, himoya, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
