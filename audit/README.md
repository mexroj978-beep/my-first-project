# AUDIT — Maktab ichki auditi

Auditorlar maktab ichki tekshiruv topilmalarini yozadi; og‘irlik (past → kritik) va bartaraf etish chorasi kuzatiladi.

SIFAT dan farqi: ommaviy 1–5 ball emas — ichki audit domeni, og‘irlik darajasi va bartaraf holati.

## Ishga tushirish

```bash
python audit/start.py
```

Web: http://localhost:19200  
Demo panel kodi: **7AUDIT**

## Testlar

```bash
python -m pytest audit/server/tests -q
```

## Imkoniyatlar

- Auditor ro‘yxatdan o‘tishi va audit paneli yaratishi
- Ochiq kod orqali topilma yuborish (`POST /api/public/board/{code}/findings`)
- Auditor holatni yangilashi, chora yozishi, o‘chirishi
- Ochiq `GET /api/public/board/{code}` — ochiq topilmalar (shaxsiy kontakt yashirin)
- Domenlar: moliyaviy, xavfsizlik, hujjat, pedagogik, infratuzilma, kadr, boshqa
- Og‘irlik: past / oddiy / yuqori / kritik
- Holat: yangi → tekshirilmoqda → tasdiqlandi / bartaraf / rad etildi / arxiv
