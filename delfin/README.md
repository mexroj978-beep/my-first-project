# DELFIN — Maktab delfin/okean kuzatuvi jurnali

Suzish, sakrash, echolokatsiya, baliq, ovoz va pod — bitta panelda.

PINGVIN dan farqi: antarktida muzlari emas — delfin, ochiq okean, echolokatsiya va pod.

## Ishga tushirish

```bash
python delfin/start.py
```

Web: http://localhost:30100  
Demo panel kodi: **7ADEL**

## Testlar

```bash
python -m pytest delfin/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: suzish, sakrash, echolokatsiya, baliq, ovoz, pod, boshqa
- Rol: kuzatuvchi, parvarishchi, rassom, fotograf, mentor, rahbar, sinfdosh
- Usul: kuzatuv, sanash, foto, chizma, yozuv, olchov, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
