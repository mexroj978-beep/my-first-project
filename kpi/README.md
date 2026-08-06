# KPI — Maktab xizmat KPI paneli

Maktab xizmatlarining asosiy ko‘rsatkichlarini **maqsad vs haqiqiy** qiymat bilan kuzating: bajarilish foizi va RAG (yashil / sariq / qizil) holat.

FIKR dan farqi: NPS tavsiya emas — operatsion KPI (davomat, xavfsizlik, moliya…).  
SIFAT dan farqi: 1–5 baho emas — maqsad/haqiqiy + foiz.  
AUDIT dan farqi: audit topilmasi emas — doimiy metrika paneli.

## Ishga tushirish

```bash
python kpi/start.py
```

Web: http://localhost:19400  
Demo panel kodi: **7AKPI**

## Testlar

```bash
python -m pytest kpi/server/tests -q
```

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi va KPI paneli yaratishi
- Ochiq kod orqali KPI yuborish (`POST /api/public/board/{code}/kpis`)
- Mas’ul holatni, chorani va haqiqiy qiymatni yangilashi / o‘chirishi
- Ochiq `GET /api/public/board/{code}` — ochiq KPI lar (shaxsiy kontakt yashirin)
- Domenlar: davomat, sifat_talim, xavfsizlik, ovqatlanish, muloqot, moliya, infra, boshqa
- Yo‘nalish: yuqori_yaxshi / past_yaxshi
- RAG: ≥100% yashil, 80–99% sariq, <80% qizil
- Holat: yangi → kuzatilmoqda → maqsadga yetdi / ogohlantirish / kritik / arxiv
