# DRON — Maktab dron klubi

Uchish missiyalari, xavfsizlik tekshiruvi va STEM amaliyotlari — bitta panelda.

ROBOT dan farqi: yer robotikasi emas — havo/dron missiyalari. KAMERA dan farqi: maktab nazorat kameralari emas — o‘quvchi uchishlari. INFORMATIKA dan farqi: umumiy dars emas — maydon/simulyator amaliyoti. FAN dan farqi: fan jurnali emas — uchish rejasi va ruxsat oqimi.

## Ishga tushirish

```bash
python dron/start.py
```

Web: http://localhost:26500  
Demo panel kodi: **7ADRO**

## Testlar

```bash
python -m pytest dron/server/tests -q
```

## Imkoniyatlar

- Koordinator/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali uchish missiyasini yuborish
- Holat, xavf darajasi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: aerofoto, xaritalash, kuzatuv, trening, tanlov, tadqiqot, boshqa
- Rol: uchuvchi, kuzatuvchi, muhandis, xavfsizlik, operator, mentor, rahbar
- Usul: maydon, simulyator, juftlik, guruh, ekspeditsiya, tanlov_kuni, boshqa
- Holat: kutilmoqda → tekshiruvda → ruxsat / qayta / bajarildi / arxiv
