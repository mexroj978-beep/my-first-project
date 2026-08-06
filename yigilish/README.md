# YIGILISH — Ota-ona yig‘ilishi

Sinf va maktab ota-ona yig‘ilishlarini rejalashtirish, e’lon qilish, ishtirokni qayd etish va bayonnoma yuritish.

OTAONA dan farqi: xabar portali emas — yig‘ilish jarayoni. PROTOKOL dan farqi: umumiy majlis emas, ota-ona yig‘ilishlari. METODBIR dan farqi: fan metodbirlashma emas.

## Ishga tushirish

```bash
python yigilish/start.py
```

Web: http://localhost:20200  
Demo panel kodi: **7AYGLS**

## Testlar

```bash
python -m pytest yigilish/server/tests -q
```

## Imkoniyatlar

- Mas’ul (sinf rahbari / o‘rinbosar) ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yig‘ilish loyihasi yuborish (`POST /api/public/panel/{code}/entries`)
- Mas’ul holatni yangilashi, ishtirokchini tuzatishi, qaror qo‘shishi, o‘chirishi
- Ochiq `GET /api/public/panel/{code}` — ochiq yig‘ilishlar (aloqa yashirin)
- Yig‘ilish turlari: sinf, umumiy, mavzuli, favqulodda, onlayn, yakka, boshqa
- Holat: rejalashtirilgan → e’lon → o‘tkazilgan → bayonnoma → yopilgan / arxiv
- Metrikalar: jami, reja, e’lon, o‘tkazilgan, bayonnoma, ishtirokchilar jami
