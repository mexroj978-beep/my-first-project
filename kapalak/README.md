# KAPALAK — Maktab kapalak kuzatuvi jurnali

Kunduzgi kapalak, tungi kapalak, gul, tuxum va g‘umbak — bitta panelda.

QUSH dan farqi: qushlar emas — kapalaklar. ASALARI dan farqi: uyasi/asal emas — dala lepidoptera kuzatuvi. GERBARIY dan farqi: o‘simlik namunasi emas — jonli kapalak hayot sikli. BIOLOGIYA/EKOLOGIYA dan farqi: dars mavzusi emas — kundalik kapalak jurnali.

## Ishga tushirish

```bash
python kapalak/start.py
```

Web: http://localhost:27200  
Demo panel kodi: **7AKAP**

## Testlar

```bash
python -m pytest kapalak/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: kunduz, tun, kochmanchi, gul, tuxum, gumbak, boshqa
- Rol: kuzatuvchi, sanovchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, xarita, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
