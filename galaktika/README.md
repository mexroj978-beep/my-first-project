# GALAKTIKA — Maktab galaktika kuzatuvi jurnali

Spiral, elliptik va notekis galaktikalar, yadro, quchoq, yorqinlik va osmon xaritasi — bitta panelda.

KOMETA dan farqi: kometalar/quyruq/koma emas — galaktika turlari, spiral quchoqlar va shakl kuzatuvi.

## Ishga tushirish

```bash
python galaktika/start.py
```

Web: http://localhost:32700  
Demo panel kodi: **7AGAL**

## Testlar

```bash
python -m pytest galaktika/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali galaktika kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: spiral, elliptik, notekis, yadro, quchog, yorug, xarita, boshqa
- Rol: kuzatuvchi, astronom, fizik, geograf, matematik, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, eskiz, solishtirish, yozuv, diagramma, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
