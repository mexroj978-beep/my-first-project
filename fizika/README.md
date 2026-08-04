# FIZIKA — Maktab fizika to‘garagi

Mas’ul **mexanika, elektr, optika, issiqlik va tajriba** mashg‘ulotlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy fizika dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **mexanika**, **elektr**, **optika**, **issiqlik**, **tajriba**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha fizika mashg‘ulotlari
- Demo idora: `7AFIZK`

## Ishga tushirish

```bash
python fizika/start.py
```

Brauzer: **http://localhost:14600**

## Testlar

```bash
python -m pytest fizika/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali fizika mashg‘uloti e’lonlari
- Lab xavfsizlik checklisti
- PostgreSQL / doimiy saqlash
