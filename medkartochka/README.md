# MEDKARTOCHKA — O‘quvchi tibbiy kartochkalari

Maktabda o‘quvchilarning asosiy tibbiy kartasi, surunkali kasallik, allergiya, emlash va jismoniy cheklov yozuvlarini bitta daftarda yuritadi.

MEDPUNKT dan farqi: kunlik murojaat/qabul emas — doimiy tibbiy karta reestri. SHIFO dan farqi: umumiy maslahat emas — hujjatli tibbiy yozuv. VASIYLIK dan farqi: ijtimoiy himoya emas — sog‘liq ma’lumotlari.

## Ishga tushirish

```bash
python medkartochka/start.py
```

Web: http://localhost:20500  
Demo daftar kodi: **7AMEDK**

## Testlar

```bash
python -m pytest medkartochka/server/tests -q
```

## Imkoniyatlar

- Mas’ul (hamshira / tibbiy xodim) ro‘yxatdan o‘tishi va daftar yaratishi
- Ochiq kod orqali karta loyihasi yuborish (`POST /api/public/panel/{code}/entries`)
- Mas’ul holatni yangilashi, ustuvorlik va qaror qo‘shishi, o‘chirishi
- Ochiq `GET /api/public/panel/{code}` — ochiq yozuvlar (aloqa yashirin)
- Karta turlari: asosiy, chronik, allergiya, emlash, cheklov, boshqa
- Holat: yangi → tekshiruvda → tasdiqlangan → kuzatuvda → yopilgan / arxiv
- Metrikalar: jami, yangi, tekshiruv, tasdiqlangan, kuzatuv, yuqori ustuvorlik
