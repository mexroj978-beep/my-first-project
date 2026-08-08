# MADANIYAT — Sinf madaniyati paneli

Sinf qiymatlari, an’analari, kelishuvlari, ezgu ishlari va madaniyat lahzalarini bitta panelda yuritish.

INNOVATSIYA dan farqi: g‘oya/prototip emas — sinf madaniyati. ETIKA dan farqi: umumiy axloq emas — kundalik sinf amaliyoti. TARBIYA dan farqi: individual tarbiya emas — jamoa madaniyati.

## Ishga tushirish

```bash
python madaniyat/start.py
```

Web: http://localhost:23500  
Demo panel kodi: **7AMADA**

## Testlar

```bash
python -m pytest madaniyat/server/tests -q
```

## Imkoniyatlar

- Mentor (o‘qituvchi) ro‘yxatdan o‘tishi va madaniyat paneli yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, kuch (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: qiymat, anana, kelishuv, ezgu, lahza, meyor, boshqa
- Ustun: hurmat, tartib, hamkorlik, masuliyat, ijod, mehmondostlik, boshqa
- Ritm: kundalik, haftalik, choraklik, tadbir, doimiy, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
