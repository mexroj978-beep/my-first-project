# NOVDA — Maktab novda / o‘sish jurnali

Balandlik, poya, barg soni, o‘sish sur’ati, yorug‘lik va sug‘orish — bitta panelda.

URUG dan farqi: urug‘ shakli/unish/ildizcha emas — novda balandligi, poya rangi, barg soni, o‘sish va tayanch.

## Ishga tushirish

```bash
python novda/start.py
```

Web: http://localhost:31700  
Demo panel kodi: **7ANVD**

## Testlar

```bash
python -m pytest novda/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali novda kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: balandlik, poya, barg_soni, osish, yoruglik, sugorish, tayanch, boshqa
- Rol: kuzatuvchi, biolog, bogbon, botanik, fotograf, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, chizma, yozuv, sugorish, boglanish, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
