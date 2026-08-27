# TELESKOP — Maktab teleskop kuzatuvi jurnali

Oy, sayyora, yulduz, tumanlik, juft yulduz, oy krateri va quyosh dog‘i — bitta panelda.

METEORIT dan farqi: yerga tushgan topilma / lab tahlili emas — optik teleskop orqali osmon jismlarini kuzatish, fokus va eskiz.

## Ishga tushirish

```bash
python teleskop/start.py
```

Web: http://localhost:33500  
Demo panel kodi: **7ATEL**

## Testlar

```bash
python -m pytest teleskop/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yozuvini yuborish
- Holat, sifat bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: oy, sayyora, yulduz, tumanlik, juft_yulduz, oy_krater, quyosh_dog, boshqa
- Rol: kuzatuvchi, astronom, fizik, rassom, matematik, mentor, sinfdosh
- Usul: kuzatuv, fokus, eskiz, foto, olchov, jurnal, solishtirish, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
