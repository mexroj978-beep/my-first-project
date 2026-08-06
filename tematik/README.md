# TEMATIK — Maktab tematik reja

Choraklik, yillik va blok tematik rejalarini yuritish: fan, soat, mavzu ketma-ketligi va tasdiqlash.

REJA dan farqi: kunlik dars jadvali emas — o‘quv davri bo‘yicha tematik reja. TAHLIL dan farqi: dars kuzatuvi emas, reja hujjati.

## Ishga tushirish

```bash
python tematik/start.py
```

Web: http://localhost:19900  
Demo panel kodi: **7ATEMT**

## Testlar

```bash
python -m pytest tematik/server/tests -q
```

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi va tematik reja paneli yaratishi
- Ochiq kod orqali reja loyihasi yuborish (`POST /api/public/panel/{code}/entries`)
- Mas’ul holatni yangilashi, soatni tuzatishi, izoh qo‘shishi, o‘chirishi
- Ochiq `GET /api/public/panel/{code}` — ochiq rejalar (aloqa yashirin)
- Reja turlari: chorak, yillik, blok, modul, fan guruhi, sinf guruhi, boshqa
- Holat: loyiha → ko‘rib chiqilmoqda → tasdiqlangan → amalda → yopilgan / arxiv
- Metrikalar: jami, loyiha, ko‘rib chiqilmoqda, tasdiqlangan, amalda, jami soat
