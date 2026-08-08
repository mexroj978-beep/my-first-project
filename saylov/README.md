# SAYLOV — O‘quvchi saylovi paneli

Sinf va maktab saylovlarida nomzodlar, dasturlar va holatlarni bitta panelda yuritish.

PARLAMENT dan farqi: sessiya qarorlari emas — saylov oqimi (nomzod → kampaniya → natija). OVOZ dan farqi: umumiy so‘rov emas — lavozimga saylov. KENGASH dan farqi: doimiy organ emas — saylov bosqichlari. LIDERLIK dan farqi: kurs katalogi emas — konkret nomzodlar. UYUSHMA dan farqi: a’zolik emas — saylov jarayoni.

## Ishga tushirish

```bash
python saylov/start.py
```

Web: http://localhost:24500  
Demo panel kodi: **7ASAYL**

## Testlar

```bash
python -m pytest saylov/server/tests -q
```

## Imkoniyatlar

- Komissiya/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali nomzod yozuvi yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, qo‘llab-quvvatlash (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Lavozim: rais, orinbosar, kotib, madaniyat, sport, fan, boshqa
- Rol: nomzod, saylovchi, kuzatuvchi, komissiya, oqituvchi, rahbar, boshqa
- Ritm: sinf_saylovi, maktab_saylovi, klub_saylovi, choraklik, yillik, qayta_saylov, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
