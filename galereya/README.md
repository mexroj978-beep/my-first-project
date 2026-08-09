# GALEREYA — Maktab o‘quvchi ishlari galereyasi

Rasm, haykal, foto, hunarmandchilik va raqamli asarlarni yuritish: texnika, kuratorlik, baholash va ko‘rgazmaga chiqarish bosqichlari.

STEND dan farqi: foje/koridor axborot stendi emas — o‘quvchi asarlari ekspozitsiyasi. ALBOM/FOTO dan farqi: albom yoki suratlar to‘plami emas — tanlov–kuratorlik–ko‘rgazma. SANAT dan farqi: dars fan emas — galereya paneli. LAVHA dan farqi: faxriy e’tirof emas — asar ekspozitsiyasi.

## Ishga tushirish

```bash
python galereya/start.py
```

Web: http://localhost:26000  
Demo panel kodi: **7AGAL**

## Testlar

```bash
python -m pytest galereya/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/kurator ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali asar yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, ifoda (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: rasm, haykal, foto, hunar, raqamli, kolleksiya, boshqa
- Rol: muallif, kurator, oqituvchi, baholovchi, tashkilotchi, ota_ona, boshqa
- Texnika: tuval, qogoz, raqamli, 3d, toqima, aralash, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
