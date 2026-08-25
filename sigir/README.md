# SIGIR — Maktab sigir/sut kuzatuvi jurnali

Yaylov, oziq, sut, molxona, buzoq va poda — bitta panelda.

QOY dan farqi: junli qo‘y emas — sutli sigir, sog‘im va buzoq. ECHKI dan farqi: tog‘ echkisi emas — o‘tloq podasi va molxona tartibi.

## Ishga tushirish

```bash
python sigir/start.py
```

Web: http://localhost:28700  
Demo panel kodi: **7ASIG**

## Testlar

```bash
python -m pytest sigir/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: yaylov, oziq, sut, molxona, buzoq, poda, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
