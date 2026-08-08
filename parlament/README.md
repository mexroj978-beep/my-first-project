# PARLAMENT — O‘quvchi parlamenti

Sessiya takliflari, qarorlar, eshituvlar va ovoz berishni bitta panelda yuritish.

KENGASH dan farqi: bayonnoma arxivi emas — parlament sessiyasi oqimi. UYUSHMA dan farqi: uyushma faoliyati emas — deputatlik va qarorlar. DEBAT/MUNOZARA dan farqi: munozara klubi emas — rasmiy taklif va ovoz. OVOZ dan farqi: oddiy so‘rovnoma emas — sessiya yozuvlari.

## Ishga tushirish

```bash
python parlament/start.py
```

Web: http://localhost:24200  
Demo panel kodi: **7APARL**

## Testlar

```bash
python -m pytest parlament/server/tests -q
```

## Imkoniyatlar

- Spiker/koordinator ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, muhimlik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: taklif, qaror, eshituv, ovozberish, komissiya, sorov, boshqa
- Rol: spiker, deputat, kotib, komissiya_rais, oquvchi_vakil, oqituvchi_maslahatchi, boshqa
- Ritm: sessiyalik, navbatdagi, shoshilinch, choraklik, yillik, maxsus, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
