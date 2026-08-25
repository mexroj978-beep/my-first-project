# O'RDAK — Maktab o‘rdak/hovuz kuzatuvi jurnali

Hovuz, oziq, suzish, uy, o‘rdakcha va xulq — bitta panelda.

TOVUQ dan farqi: quruq tovuqxona emas — suvli hovuz va suzish. AYIQ dan farqi: qishlovchi yovvoyi hayvon emas — maktab o‘rdaklari. BIOLOGIYA dan farqi: umumiy dars emas — kundalik hovuz kuzatuvi paneli.

## Ishga tushirish

```bash
python ordak/start.py
```

Web: http://localhost:28300  
Demo panel kodi: **7AORD**

## Testlar

```bash
python -m pytest ordak/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: hovuz, oziq, suzish, uy, ordakcha, xulq, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
