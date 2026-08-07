# JAMOA — Jamoa ishi paneli

Sinf jamoalarining vazifa, rol, yig‘ilish va taqdimotlarini bitta panelda yuritish.

LOYIHA dan farqi: yakka loyiha emas — jamoa ishi va rollar. TADBIRKORLIK dan farqi: biznes g‘oyasi emas — guruh hamkorligi. VAZIFA dan farqi: shaxsiy uy vazifasi emas — jamoa vazifasi va taqsimot.

## Ishga tushirish

```bash
python jamoa/start.py
```

Web: http://localhost:22900  
Demo panel kodi: **7AJAMO**

## Testlar

```bash
python -m pytest jamoa/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va jamoa paneli yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: vazifa, rol, yigilish, taqdimot, muammo, yordam, boshqa
- Bosqich: rejalash, taqsimlash, bajarish, tekshirish, taqdim, boshqa
- Holat: reja → jarayonda → tekshiruvda / tayyor / yakun / arxiv
