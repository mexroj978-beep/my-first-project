# MATERIAL — Dars materiallari banki

O‘qituvchilar dars materiallarini bir joyda saqlash, baham ko‘rish va tasdiqlash: dars rejasi, taqdimot, varaqa, test va video.

DARSLIK dan farqi: katalog emas — jamoa material banki (yuborish, holat, nashr). TEMATIK dan farqi: choraklik tematik reja emas, alohida dars resurslari.

## Ishga tushirish

```bash
python material/start.py
```

Web: http://localhost:20100  
Demo bank kodi: **7AMTRL**

## Testlar

```bash
python -m pytest material/server/tests -q
```

## Imkoniyatlar

- Kutubxonachi / metodist ro‘yxatdan o‘tishi va material banki yaratishi
- Ochiq kod orqali material yuborish (`POST /api/public/bank/{code}/entries`)
- Mas’ul holatni yangilashi, sahifa sonini tuzatishi, izoh qo‘shishi, o‘chirishi
- Ochiq `GET /api/public/bank/{code}` — nashr qilingan materiallar (aloqa yashirin)
- Material turlari: dars rejasi, taqdimot, varaqa, test, video, amaliyot, boshqa
- Holat: yangi → ko‘rildi → tasdiqlangan → nashr → yangilanish / arxiv
- Metrikalar: jami, yangi, tasdiqlangan, nashr, sahifalar jami
