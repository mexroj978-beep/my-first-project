# TAQRIZ — O‘zaro taqriz paneli

O‘quvchilarning insho, loyiha, kod va taqdimotlariga tengdosh taqrizini bitta panelda yuritish.

JAMOA dan farqi: jamoa vazifasi emas — yakka ishga tengdosh fikri. BAHQ / REFLEKSIYA dan farqi: o‘z ishini baholash emas — boshqa o‘quvchi ishini ko‘rib chiqish. MENTOR dan farqi: ustoz-shogird emas — tengdoshlar o‘rtasidagi taqriz.

## Ishga tushirish

```bash
python taqriz/start.py
```

Web: http://localhost:23000  
Demo panel kodi: **7ATAQR**

## Testlar

```bash
python -m pytest taqriz/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va taqriz paneli yaratishi
- Ochiq kod orqali taqriz yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: insho, loyiha, taqdimot, kod, chizma, laboratoriya, boshqa
- Bosqich: oqish, izoh, baholash, muhokama, yakuniy, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
