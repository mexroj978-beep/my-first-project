# BALIQ — Maktab baliq / akvarium jurnali

Suzgich, tangacha, suzish, suv, oziq va nafas — bitta panelda.

QISQICHBAQA dan farqi: qisqich/qobiq/yon yurish emas — suzgich, tangacha, suzish va suv sifati.

## Ishga tushirish

```bash
python baliq/start.py
```

Web: http://localhost:30700  
Demo panel kodi: **7ABAL**

## Testlar

```bash
python -m pytest baliq/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: suzgich, tangacha, suzish, suv, oziq, nafas, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
