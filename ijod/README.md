# IJOD — Maktab ijod studiyasi

O‘quvchilar ijodiy ishlari: she’r, rasm, hunar, sahna, ko‘rgazma va videolarni bitta panelda yuritish.

SANAT dan farqi: umumiy san’at katalogi emas — ijodiy studiyaning ish paneli. MUSIQA/RAQS/TEATR dan farqi: bitta janr emas — turli ijod shakllari. ADABIYOT dan farqi: faqat matn emas — vizual va sahna ishlari ham. KLUB dan farqi: a’zolik emas — ijodiy ishlar oqimi.

## Ishga tushirish

```bash
python ijod/start.py
```

Web: http://localhost:24100  
Demo panel kodi: **7AIJOD**

## Testlar

```bash
python -m pytest ijod/server/tests -q
```

## Imkoniyatlar

- Ijod koordinatorining ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, ijod darajasi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: sher, rasm, hunar, sahna, korgazma, video, boshqa
- Rol: oquvchi, mentor, hakam, klub_rahbari, oqituvchi, tomoshabin, boshqa
- Ritm: bir_martalik, haftalik, oylik, choraklik, festival, shoshilinch, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
