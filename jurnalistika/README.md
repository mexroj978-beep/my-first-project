# JURNALISTIKA — Maktab jurnalistika klubi

Mas’ul **yangilik, intervyu, reportaj, foto va video** materiallarini yuritadi; redaksiya kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy jurnalistika dasturi: sana, janr va nashr holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Redaksiya yaratish (ulashiladigan kod)
- Material qo‘shish / o‘chirish
- Holatni almashtirish: **g‘oya** ↔ **yozuv** ↔ **tahrir** ↔ **tekshiruv** ↔ **nashr** ↔ **arxiv** ↔ **bekor**
- Janr: **yangilik**, **intervyu**, **reportaj**, **foto**, **video**, **boshqa**
- Ochiq sahifa: redaksiya kodi bo‘yicha materiallar
- Demo redaksiya: `7AJURN`

## Ishga tushirish

```bash
python jurnalistika/start.py
```

Brauzer: **http://localhost:15400**

## Testlar

```bash
python -m pytest jurnalistika/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali nashr e’lonlari
- PDF gazeta yig‘indisi
- PostgreSQL / doimiy saqlash
