# MEDUZA — Maktab meduza / okean suzuvchi jurnali

Qo‘ng‘iroq, paypoq, nur, oqim, chaqish va koloniya — bitta panelda.

AKULA dan farqi: ov va tish emas — meduza qo‘ng‘irog‘i, paypoqlar, bioluminestsensiya va oqimda suzish.

## Ishga tushirish

```bash
python meduza/start.py
```

Web: http://localhost:30400  
Demo panel kodi: **7AMED**

## Testlar

```bash
python -m pytest meduza/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: qongiroq, paypoq, nur, oqim, chaqish, koloniya, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
