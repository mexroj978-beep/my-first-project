# VIDEO — Maktab video studiyasi

Sinf va maktab video loyihalarini bitta panelda yuritish: reportaj, hujjatli, vlog, syomka, montaj va nashr.

KINO dan farqi: badiiy film ishlab chiqarish emas — qisqa video oqimi (ssenariy → syomka → montaj → nashr). FOTO dan farqi: kadr emas — harakatli video. PODKAST / RADIO dan farqi: audio emas — video. FESTIVAL / MADANIYAT dan farqi: sahna dasturi emas — video yozuvlari. JURNALISTIKA dan farqi: umumiy media emas — studiyaviy video paneli.

## Ishga tushirish

```bash
python video/start.py
```

Web: http://localhost:25200  
Demo panel kodi: **7AVID**

## Testlar

```bash
python -m pytest video/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, foydalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: reportaj, hujjatli, reklama, talim, tadbir, vlog, boshqa
- Rol: operator, rejissor, muharrir, ssenarist, tashkilotchi, ota_ona, boshqa
- Format: syomka, montaj, rang_korreksiya, nashr, treyler, jonli, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
