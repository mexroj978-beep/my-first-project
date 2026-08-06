# SIFAT — Maktab xizmat sifati

Ota-ona va o‘quvchilar maktab xizmatlarini 1–5 ball bilan baholaydi; mas’ul chora ko‘radi va o‘rtacha ballni kuzatadi.

MUROJAAT dan farqi: shikoyat/javob oqimi o‘rniga xizmat yo‘nalishi + ball (1–5) va o‘rtacha sifat ko‘rsatkichi.

## Ishga tushirish

```bash
python sifat/start.py
```

Web: http://localhost:19100  
Demo panel kodi: **7ASIFT**

## Testlar

```bash
python -m pytest sifat/server/tests -q
```

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi va sifat paneli yaratishi
- Ochiq kod orqali baho yuborish (`POST /api/public/panel/{code}/reviews`)
- Mas’ul holatni yangilashi, chora yozishi, o‘chirishi
- Ochiq `GET /api/public/panel/{code}` — ochiq baholar (shaxsiy kontakt yashirin)
- Yo‘nalishlar: oshxona, tozalik, dars, kutubxona, sport, transport, medpunkt, boshqa
- Ball: 1–5
- Holat: yangi → ko‘rib chiqilmoqda → qabul qilindi / chora ko‘rildi / rad etildi / arxiv
