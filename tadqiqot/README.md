# TADQIQOT — O‘quvchi tadqiqot paneli

Gipoteza, tajriba, manba va taqdimotlarni bitta panelda yuritish.

LABORATORIYA dan farqi: uskunalar inventari emas — tadqiqot ishlari oqimi. FAN dan farqi: fan katalogi emas — individual tadqiqot yozuvlari. LOYIHA dan farqi: umumiy loyiha emas — ilmiy gipoteza va natija. OLIMPIADA dan farqi: musobaqa emas — tadqiqot jarayoni. PORTFOLIO dan farqi: yakuniy to‘plam emas — ishning bosqichlari.

## Ishga tushirish

```bash
python tadqiqot/start.py
```

Web: http://localhost:24300  
Demo panel kodi: **7ATADQ**

## Testlar

```bash
python -m pytest tadqiqot/server/tests -q
```

## Imkoniyatlar

- Rahbar/koordinator ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, chuqurlik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: gipoteza, tajriba, sorovnoma, manba, maqola, taqdimot, boshqa
- Rol: tadqiqotchi, rahbar, hammuallif, ekspert, kutubxonachi, oqituvchi, boshqa
- Ritm: bir_martalik, haftalik, oylik, choraklik, yillik, konferensiya, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
