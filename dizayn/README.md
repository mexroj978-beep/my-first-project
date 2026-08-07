# DIZAYN — Dizayn fikrlash

O‘quvchining empatiya, muammo, g‘oya, prototip va sinov mashqlarini bitta dizayn fikrlash panelida yuritish.

MOLIYA dan farqi: byudjet/jamg‘arma emas — foydalanuvchini tushunish va yechimni sinash. SANAT dan farqi: dekorativ ish emas — muammoga yo‘naltirilgan prototip. KIBER dan farqi: tahdid himoyasi emas — innovatsion fikrlash bosqichlari.

## Ishga tushirish

```bash
python dizayn/start.py
```

Web: http://localhost:22700  
Demo panel kodi: **7ADIZN**

## Testlar

```bash
python -m pytest dizayn/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va dizayn panel yaratishi
- Ochiq kod orqali mashq yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: empatiya, muammo, goya, prototip, sinov, hikoya, takrorlash, boshqa
- Bosqich: kuzatish, aniqlash, goyalash, yasash, sinash, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
