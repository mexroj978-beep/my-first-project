# TARBIYA — Maktab tarbiya jurnali

Maktabda tarbiyaviy suhbat, tadbir, qadriyat darsi, mehnat va vatanparvarlik yozuvlarini bitta jurnalda yuritadi.

RAHBAR dan farqi: individual sinf rahbar daftari emas — maktab bo‘ylab tarbiya faoliyati. XULQ dan farqi: intizom jarimasi emas — ijobiy tarbiyaviy ish. YIGILISH dan farqi: ota-ona yig‘ilishi emas — o‘quvchi/sinf tadbirlari.

## Ishga tushirish

```bash
python tarbiya/start.py
```

Web: http://localhost:20600  
Demo jurnal kodi: **7ATRBY**

## Testlar

```bash
python -m pytest tarbiya/server/tests -q
```

## Imkoniyatlar

- Mas’ul (tarbiyachi / o‘rinbosar) ro‘yxatdan o‘tishi va jurnal yaratishi
- Ochiq kod orqali yozuv loyihasi yuborish (`POST /api/public/panel/{code}/entries`)
- Mas’ul holatni yangilashi, ustuvorlik va xulosa qo‘shishi, o‘chirishi
- Ochiq `GET /api/public/panel/{code}` — ochiq yozuvlar (aloqa yashirin)
- Faoliyat turlari: suhbat, tadbir, qadriyat, mehnat, vatanparvarlik, boshqa
- Holat: yangi → rejalashtirilgan → o‘tkazilgan → baholangan → yopilgan / arxiv
- Metrikalar: jami, yangi, reja, o‘tkazilgan, baholangan, yuqori ustuvorlik
