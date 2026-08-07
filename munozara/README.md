# MUNOZARA — Sinf munozarasi paneli

Sinfdagi mavzu, tezis, dalil, qarshi fikr va xulosalarni bitta panelda yuritish.

DEBAT dan farqi: to‘garak turniri emas — dars ichidagi tuzilgan munozara. TAQRIZ dan farqi: ishga taqriz emas — fikr almashish. JAMOA dan farqi: jamoa vazifasi emas — munozara hissasi.

## Ishga tushirish

```bash
python munozara/start.py
```

Web: http://localhost:23100  
Demo panel kodi: **7AMUNO**

## Testlar

```bash
python -m pytest munozara/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va munozara paneli yaratishi
- Ochiq kod orqali hissa yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: mavzu, tezis, dalil, qarshi, savol, xulosa, boshqa
- Bosqich: tayyorlov, ochilish, bahs, aks_dalil, yakunlash, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
