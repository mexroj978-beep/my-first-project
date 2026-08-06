# VASIYLIK — Vasiylik va homiylik reestri

Maktabda o‘quvchilarning vasiy, homiy, vaqtincha yoki davlat qaramog‘idagi holatlarini bitta daftarda yuritadi.

OTAONA dan farqi: xabar portali emas — hujjatli vasiylik hisobi. RAHBAR dan farqi: sinf rahbar suhbatlari emas — vasiy/homiy ishlari. MEDPUNKT dan farqi: tibbiy murojaat emas — qonuniy va ijtimoiy himoya yozuvlari.

## Ishga tushirish

```bash
python vasiylik/start.py
```

Web: http://localhost:20400  
Demo daftar kodi: **7AVASY**

## Testlar

```bash
python -m pytest vasiylik/server/tests -q
```

## Imkoniyatlar

- Mas’ul (ijtimoiy pedagog / direktor o‘rinbosari) ro‘yxatdan o‘tishi va daftar yaratishi
- Ochiq kod orqali yozuv loyihasi yuborish (`POST /api/public/panel/{code}/entries`)
- Mas’ul holatni yangilashi, ustuvorlik va qaror qo‘shishi, o‘chirishi
- Ochiq `GET /api/public/panel/{code}` — ochiq yozuvlar (aloqa yashirin)
- Ish turlari: vasiy, homiy, vaqtincha, oilaviy, davlat, boshqa
- Holat: yangi → tekshiruvda → tasdiqlangan → kuzatuvda → yopilgan / arxiv
- Metrikalar: jami, yangi, tekshiruv, tasdiqlangan, kuzatuv, yuqori ustuvorlik
