# HAKATON — Maktab hakatoni paneli

Sinf va maktab hakatonlarini bitta panelda yuritish: jamoalar, g‘oyalar, stack va holat.

MUSOBAQA dan farqi: umumiy musobaqa emas — vaqtli hakaton sprinti. OLIMPIADA dan farqi: fan olimpiadasi emas — jamoaviy prototip ishlab chiqish. KONFERENTSIYA dan farqi: ma’ruza/tezis emas — demo va kod. ROBOT / INFORMATIKA dan farqi: katalog emas — hakaton yozuvlari. LOYIHA / INNOVATSIYA dan farqi: uzoq loyiha emas — qisqa sprint oqimi. TADBIR dan farqi: umumiy tadbir emas — hakaton formati.

## Ishga tushirish

```bash
python hakaton/start.py
```

Web: http://localhost:24800  
Demo panel kodi: **7AHAKA**

## Testlar

```bash
python -m pytest hakaton/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, foydalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: dasturlash, robototexnika, dizayn, iot, suniy_intellekt, ijtimoiy, boshqa
- Rol: ishtirokchi, kapitan, mentor, hakam, tashkilotchi, ota_ona, boshqa
- Format: sprint_24, sprint_48, onlayn, gibrid, jamoa, yakka, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
