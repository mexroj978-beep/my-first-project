# INNOVATSIYA — Maktab innovatsiya paneli

O‘quvchi va o‘qituvchi innovatsion g‘oyalari, prototiplari, tajribalari va natijalarini bitta panelda yuritish.

LIDERLIK dan farqi: liderlik tashabbusi emas — innovatsiya quvuri. TADBIRKORLIK dan farqi: biznes emas — ta’lim innovatsiyasi. LOYIHA dan farqi: umumiy loyiha emas — g‘oyadan joriy etishgacha bosqichlar.

## Ishga tushirish

```bash
python innovatsiya/start.py
```

Web: http://localhost:23400  
Demo panel kodi: **7AINNV**

## Testlar

```bash
python -m pytest innovatsiya/server/tests -q
```

## Imkoniyatlar

- Mentor (o‘qituvchi) ro‘yxatdan o‘tishi va innovatsiya paneli yaratishi
- Ochiq kod orqali g‘oya yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, baho (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: goya, prototip, tajriba, loyiha, natija, taklif, boshqa
- Bosqich: goya, tadqiq, prototip, sinov, joriy, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
