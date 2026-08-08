# PODKAST — Maktab podkast studiyasi

Sinf va maktab podkast epizodlarini bitta panelda yuritish: intervyu, yangilik, hikoya, yozuv, montaj va nashr.

RADIO dan farqi: jonli efir jadvali emas — epizod oqimi (skript → yozuv → montaj → nashr). GAZETA dan farqi: matbuot emas — audio. FOTO / KINO dan farqi: kadr/video emas — ovoz. FESTIVAL / MADANIYAT dan farqi: sahna dasturi emas — podkast yozuvlari. JURNALISTIKA dan farqi: umumiy media emas — studiyaviy podkast paneli.

## Ishga tushirish

```bash
python podkast/start.py
```

Web: http://localhost:25100  
Demo panel kodi: **7APOD**

## Testlar

```bash
python -m pytest podkast/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, foydalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: intervyu, yangilik, hikoya, talim, fan, musiqa, boshqa
- Rol: boshlovchi, mehmon, muharrir, ovoz_muhandisi, tashkilotchi, ota_ona, boshqa
- Format: yozuv, montaj, nashr, jonli_efir, seriya, treyler, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
