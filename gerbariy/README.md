# GERBARIY — Maktab gerbariy jurnali

Barg, gul, novda, presslash va katalog — bitta panelda.

ISSIQXONA dan farqi: jonli o‘stirish emas — presslangan namuna jurnali. BIOLOGIYA dan farqi: dars mavzusi emas — kundalik gerbariy yig‘imi. EKOLOGIYA dan farqi: umumiy tabiat emas — yorliqlangan o‘simlik kolleksiyasi. ASALARI/AKVARIUM dan farqi: hayvon/uya emas — o‘simlik namunalari.

## Ishga tushirish

```bash
python gerbariy/start.py
```

Web: http://localhost:27000  
Demo panel kodi: **7AGER**

## Testlar

```bash
python -m pytest gerbariy/server/tests -q
```

## Imkoniyatlar

- Gerbariychi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali namuna yuborish
- Holat, sifat bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: barg, gul, novda, ildiz, sporali, joylashuv, boshqa
- Rol: yiguvchi, presslovchi, tasvirchi, katalogchi, mentor, rahbar, sinfdosh
- Usul: yigim, presslash, quritish, yorliqlash, katalog, ekspozitsiya, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
