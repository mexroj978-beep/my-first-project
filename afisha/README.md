# AFISHA — Maktab tadbir afishasi paneli

Konsert, spektakl, sport, fan, bayram va ochiq dars afishalarini bitta panelda yuritish: plakat, banner, stend, flayer, story va maket bosqichlari.

EKRAN dan farqi: LED slotlari emas — chop etiladigan yoki osiladigan afisha. BYULLETEN / BLOG dan farqi: davriy nashr emas — tadbir afishasi. ELON dan farqi: oddiy e’lon doskasi emas — dizayn, chop va joylashish zanjiri. FESTIVAL / TADBIR dan farqi: tadbirning o‘zi emas — uning vizual e’lon materiali.

## Ishga tushirish

```bash
python afisha/start.py
```

Web: http://localhost:25700  
Demo panel kodi: **7AAFI**

## Testlar

```bash
python -m pytest afisha/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali afisha yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, foydalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: konsert, spektakl, sport, fan, bayram, ochiq_dars, boshqa
- Rol: dizayner, muharrir, chop_etuvchi, joylashtiruvchi, tashkilotchi, ota_ona, boshqa
- Format: plakat, banner, stend, flayer, story, maket, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
