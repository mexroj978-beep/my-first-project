# METODBIR — Maktab metodbirlashma

Fan metodbirlashma yig‘ilishlarini yuritish: kun tartibi, ishtirokchilar, bayonnoma va qarorlar.

PROTOKOL dan farqi: umumiy majlis bayonnomasi emas — fan metodbirlashma (navbatdagi, seminar, ochiq dars) paneli. TEMATIK dan farqi: tematik reja hujjati emas, yig‘ilish jarayoni.

## Ishga tushirish

```bash
python metodbir/start.py
```

Web: http://localhost:20000  
Demo panel kodi: **7AMETD**

## Testlar

```bash
python -m pytest metodbir/server/tests -q
```

## Imkoniyatlar

- Rais / mas’ul ro‘yxatdan o‘tishi va metodbirlashma paneli yaratishi
- Ochiq kod orqali yig‘ilish loyihasi yuborish (`POST /api/public/panel/{code}/entries`)
- Mas’ul holatni yangilashi, ishtirokchi sonini tuzatishi, qaror izohi qo‘shishi, o‘chirishi
- Ochiq `GET /api/public/panel/{code}` — ochiq yig‘ilishlar (aloqa yashirin)
- Yig‘ilish turlari: navbatdagi, ochiq dars, seminar, trening, tahlil, reja muhokama, boshqa
- Holat: rejalashtirilgan → o‘tkazilgan → bayonnoma → tasdiqlangan → yopilgan / arxiv
- Metrikalar: jami, rejalashtirilgan, o‘tkazilgan, bayonnoma, tasdiqlangan, jami ishtirokchi
