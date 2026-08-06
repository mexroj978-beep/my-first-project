# OLIMPIADA — Maktab olimpiadasi

Fan olimpiadalariga ishtirokchilarni ro‘yxatga olish, bosqich (maktab → tuman → viloyat → respublika) va holatni kuzatish.

MUSOBAQA dan farqi: sport musobaqasi emas — fan olimpiadasi (ball, bosqich, g‘olib). YUKLAMA dan farqi: dars soati emas, o‘quvchi ishtiroki.

## Ishga tushirish

```bash
python olimpiada/start.py
```

Web: http://localhost:19600  
Demo panel kodi: **7AOLMP**

## Testlar

```bash
python -m pytest olimpiada/server/tests -q
```

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi va olimpiada paneli yaratishi
- Ochiq kod orqali ariza yuborish (`POST /api/public/panel/{code}/entries`)
- Mas’ul holatni yangilashi, izoh yozishi, o‘chirishi
- Ochiq `GET /api/public/panel/{code}` — ochiq ishtirokchilar (telefon yashirin)
- Fanlar: matematika, fizika, kimyo, biologiya, informatika, ona tili, ingliz, tarix, geografiya, boshqa
- Bosqich: maktab / tuman / viloyat / respublika
- Holat: ariza → qabul → tayyorlov → ishtirok → g‘olib / arxiv
- Metrikalar: jami, o‘rtacha ball, yuqori ball (≥85), g‘oliblar
