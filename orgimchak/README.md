# ORGIMCHAK — Maktab o‘rgimchak kuzatuvi jurnali

To‘r, ov, yashash joyi, tuxum uyasi, gumbak va zahar — bitta panelda.

CHUMOLI dan farqi: chumoli koloniyasi emas — o‘rgimchak to‘ri va ovi. KAPALAK dan farqi: kapalak hayot sikli emas — araxnologiya dala kuzatuvi. ASALARI dan farqi: asal/uya asalarichilik emas — yakka o‘rgimchaklar to‘ri. BIOLOGIYA/EKOLOGIYA dan farqi: umumiy dars emas — o‘rgimchak kuzatuvi paneli.

## Ishga tushirish

```bash
python orgimchak/start.py
```

Web: http://localhost:27400  
Demo panel kodi: **7AORG**

## Testlar

```bash
python -m pytest orgimchak/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: tor, ov, uy, tuxum, gumbak, zahar, boshqa
- Rol: kuzatuvchi, sanovchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, xarita, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
