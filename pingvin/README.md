# PINGVIN — Maktab pingvin/antarktida kuzatuvi jurnali

Suzish, koloniyа, baliq, ovoz, nasl va muz — bitta panelda.

KENGURU dan farqi: cho‘l va sakrash emas — pingvin, suzish, koloniyа va antarktida muzlari.

## Ishga tushirish

```bash
python pingvin/start.py
```

Web: http://localhost:30000  
Demo panel kodi: **7APIN**

## Testlar

```bash
python -m pytest pingvin/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: suzish, koloniya, baliq, ovoz, nasl, muz, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
