# TOSHBAQA — Maktab toshbaqa / suv toshbaqasi kuzatuvi jurnali

Qobiq, oziqlanish, suzish, quyoshda isinish, uyqu va izlar — bitta panelda.

QURBAQA dan farqi: amfibiya/hovuzcha emas — toshbaqa parvarishi va harakati. AKVARIUM dan farqi: baliq emas — qobiqli sudralib yuruvchi. EKOLOGIYA/BIOLOGIYA dan farqi: umumiy dars emas — kundalik toshbaqa kuzatuvi paneli.

## Ishga tushirish

```bash
python toshbaqa/start.py
```

Web: http://localhost:27600  
Demo panel kodi: **7ATBA**

## Testlar

```bash
python -m pytest toshbaqa/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: qobiq, oziq, suzish, quyosh, uyqu, iz, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
