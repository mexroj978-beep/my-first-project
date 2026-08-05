# DIAGNOSTIKA — Pedagogik diagnostika

Kirish, oraliq va yakuniy diagnostika yozuvlarini yuritadi; jurnal kodi orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python diagnostika/start.py
```

Web: http://localhost:18300  
Demo jurnal kodi: **7ADIAG**

## Testlar

```bash
python -m pytest diagnostika/server/tests -q
```

## Imkoniyatlar

- Metodist ro‘yxatdan o‘tishi va diagnostika jurnali yaratishi
- Diagnostika yozuvi qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/board/{code}` — diagnostika yozuvlari
- Turlar: kirish, oraliq, yakuniy, individual, monitoring, korreksiya, boshqa
- Yo‘nalish: o‘qish, yozuv, hisob, nutq, fan, xulq, umumiy
- Holat: reja → o‘tkazildi → tahlil → tavsiya → yakun / kechikkan / bekor
