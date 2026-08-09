# STEND — Maktab stend / ko‘rgazma paneli

Foje, koridor, kutubxona va hovlidagi axborot stendlari uchun materiallarni yuritish: mavzu, joylashuv, dizayn–montaj–yangilash bosqichlari.

AFISHA dan farqi: chop etiladigan plakat emas — joydagi stend kontenti. EKRAN dan farqi: LED/slayd emas — jismoniy stend. LAVHA dan farqi: faxriy e’tirof emas — axborot/ko‘rgazma stendi. BYULLETEN/BLOG dan farqi: nashr emas — joylashtirilgan stend paneli.

## Ishga tushirish

```bash
python stend/start.py
```

Web: http://localhost:25900  
Demo panel kodi: **7ASTE**

## Testlar

```bash
python -m pytest stend/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/muharrir ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali stend materialini yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, ko‘rinish (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: fan, tarix, ekolog, ijod, sport, xavfsizlik, boshqa
- Rol: dizayner, muharrir, joylashtiruvchi, moderator, tashkilotchi, ota_ona, boshqa
- Joy: foje, koridor, kutubxona, oshxona, hovli, mobil, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
