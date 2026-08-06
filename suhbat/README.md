# SUHBAT — Ota-ona suhbatlari

O‘qituvchi va ota-ona o‘rtasidagi individual, umumiy va chorak yakuni suhbatlarini rejalashtirish, o‘tkazish va natijani yozib borish.

OTAONA dan farqi: umumiy xabarlar emas — suhbat jadvali va natijasi. UCHRASHUV dan farqi: umumiy uchrashuvlar emas — ota-ona–o‘qituvchi suhbatlari. YIGILISH dan farqi: xodimlar yig‘ilishi emas.

## Ishga tushirish

```bash
python suhbat/start.py
```

Web: http://localhost:21000  
Demo panel kodi: **7ASUHB**

## Testlar

```bash
python -m pytest suhbat/server/tests -q
```

## Imkoniyatlar

- Mas’ul (sinf rahbari) ro‘yxatdan o‘tishi va suhbat paneli yaratishi
- Ochiq kod orqali suhbat yozuvi (`POST /api/public/panel/{code}/entries`)
- Mas’ul holat, ustuvorlik, natija (1–5) va xulosani yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Turlar: individual, umumiy, chorak, muammo, akademik, boshqa
- Mavzu: baho, davomat, xulq, uyvazifa, kelajak, boshqa
- Holat: yangi → rejalashtirilgan → jarayonda → baholangan / yopilgan / arxiv
