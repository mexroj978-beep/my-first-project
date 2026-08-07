# MEDIATSIYA — Sinf mediatsiya paneli

Sinfdagi nizolar, ehtiyojlar, takliflar va kelishuvlarni bitta panelda yuritish.

MUNOZARA dan farqi: munozara hissasi emas — tinch mediatsiya ishi. DEBAT dan farqi: bahs turniri emas — taraflarni tinglash va kelishuv. XULQ dan farqi: intizom jarimasi emas — ixtiyoriy mediatsiya.

## Ishga tushirish

```bash
python mediatsiya/start.py
```

Web: http://localhost:23200  
Demo panel kodi: **7AMEDI**

## Testlar

```bash
python -m pytest mediatsiya/server/tests -q
```

## Imkoniyatlar

- Mediator (o‘qituvchi) ro‘yxatdan o‘tishi va mediatsiya paneli yaratishi
- Ochiq kod orqali ish yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, baho (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: nizo, ehtiyoj, taklif, kelishuv, kuzatuv, boshqa
- Bosqich: ariza, tinglash, gaplashuv, kelishuv, kuzatuv, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
