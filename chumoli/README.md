# CHUMOLI — Maktab chumoli kuzatuvi jurnali

Ishchi, malika, askar, uya, iz va oziq — bitta panelda.

KAPALAK dan farqi: kapalak hayot sikli emas — chumoli koloniyasi. ASALARI dan farqi: asal/uya asalarichilik emas — yer chumolilari izi va oziq oqimi. QUSH/GERBARIY dan farqi: qush yoki o‘simlik namunasi emas — kundalik mirmokologiya jurnali. BIOLOGIYA/EKOLOGIYA dan farqi: umumiy dars emas — chumoli kuzatuvi paneli.

## Ishga tushirish

```bash
python chumoli/start.py
```

Web: http://localhost:27300  
Demo panel kodi: **7ACHU**

## Testlar

```bash
python -m pytest chumoli/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: ishchi, malika, askar, uya, iz, oziq, boshqa
- Rol: kuzatuvchi, sanovchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, xarita, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
