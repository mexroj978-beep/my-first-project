# TAHLIL — Maktab dars tahlili

Ochiq dars, o‘zaro tashrif va nazorat kuzatuvlarini yuritish: o‘qituvchi, kuzatuvchi, fan, baho va tavsiyalar.

ATTESTATSIYA dan farqi: yillik attestation emas — har bir dars kuzatuvi. MONITORING dan farqi: umumiy KPI emas, bitta darsning sifat tahlili.

## Ishga tushirish

```bash
python tahlil/start.py
```

Web: http://localhost:19800  
Demo panel kodi: **7ATAHL**

## Testlar

```bash
python -m pytest tahlil/server/tests -q
```

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi va tahlil paneli yaratishi
- Ochiq kod orqali dars tahlili loyihasi yuborish (`POST /api/public/panel/{code}/entries`)
- Mas’ul holatni yangilashi, bahoni tuzatishi, tavsiya qo‘shishi, o‘chirishi
- Ochiq `GET /api/public/panel/{code}` — ochiq tahlillar (aloqa yashirin)
- Kuzatuv turlari: ochiq dars, o‘zaro tashrif, nazorat, attestat, demo, mentorlik, boshqa
- Holat: loyiha → baholangan → muhokamada → tasdiqlangan → yopilgan / arxiv
- Metrikalar: jami, loyiha, baholangan, tasdiqlangan, o‘rtacha baho
