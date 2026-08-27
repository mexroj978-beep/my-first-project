# OBSERVATORIYA — Maktab observatoriya sessiya jurnali

Gumbaz ochish, mehmon kechasi, ob-havo tekshiruvi, asbob tayyorlash va ekskursiya — bitta panelda.

TELESKOP dan farqi: bitta optik kuzatuv yozuvi emas — observatoriya binosi / gumbaz sessiyasini boshqarish (ochish, mehmonlar, ob-havo, asboblar, ekskursiya).

## Ishga tushirish

```bash
python observatoriya/start.py
```

Web: http://localhost:33600  
Demo panel kodi: **7AOBS**

## Testlar

```bash
python -m pytest observatoriya/server/tests -q
```

## Imkoniyatlar

- Operator/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali sessiya yozuvini yuborish
- Holat, sifat bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: gumbaz, mehmon, ob_havo, asbob, ekskursiya, kalibrlash, tungi_smena, boshqa
- Rol: operator, gid, meteorolog, texnik, oquvchi, mentor, mehmon
- Usul: ochish, tekshiruv, tayyorlash, ekskursiya, jurnal, yopish, hisobot, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
