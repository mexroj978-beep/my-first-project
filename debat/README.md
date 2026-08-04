# DEBAT — Maktab debat to‘garagi

Mas’ul **mavzu, turnir, mashq, jamoa va olimpiada** mashg‘ulotlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy debat dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **mavzu**, **turnir**, **mashq**, **jamoa**, **olimpiada**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha debat mashg‘ulotlari
- Demo idora: `7ADEBT`

## Ishga tushirish

```bash
python debat/start.py
```

Brauzer: **http://localhost:15000**

## Testlar

```bash
python -m pytest debat/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali debat e’lonlari
- Turnir ballari va jamoa reytingi
- PostgreSQL / doimiy saqlash
