# KIBER — Raqamli xavfsizlik

O‘quvchining phishing, zararli dastur, ijtimoiy injeneriya, firibgarlik va xavfsiz brauzer mashqlarini bitta kiberxavfsizlik panelida yuritish.

ETIKA dan farqi: maxfiylik/odob qarori emas — tahdidni aniqlash, himoya qilish va xabar berish. XAVFSIZLIK dan farqi: jismoniy punkt emas — raqamli xavf mashqlari. INTELLEKT dan farqi: SI prompt emas — kiber tahdidlar.

## Ishga tushirish

```bash
python kiber/start.py
```

Web: http://localhost:22500  
Demo panel kodi: **7AKIBR**

## Testlar

```bash
python -m pytest kiber/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va kiber panel yaratishi
- Ochiq kod orqali mashq yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: phishing, malware, ijtimoiy_injeneriya, firibgarlik, parol_2fa, xavfsiz_brauzer, maxfiy_ulashish, boshqa
- Bosqich: aniqlash, baholash, himoya, xabarlash, mashq, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
