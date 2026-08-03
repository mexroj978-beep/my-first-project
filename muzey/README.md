# MUZEY — Maktab muzeyi

Mas’ul **tarixiy, san’at, fan, o‘quvchi ishlari va yodgorlik** ekspozitsiyalarini yuritadi; idora kodi orqali afisha va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy muzey dasturi: sana, tur va ekspozitsiya holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Ekspozitsiya qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlash** ↔ **elon** ↔ **ekspozitsiya** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **tarixiy**, **sanat**, **fan**, **oquvchi**, **yodgorlik**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ekspozitsiyalar
- Demo idora: `7AMUZY`

## Ishga tushirish

```bash
python muzey/start.py
```

Brauzer: **http://localhost:13200**

## Testlar

```bash
python -m pytest muzey/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali ekspozitsiya e’lonlari
- Afisha PDF / mehmonlar ro‘yxati
- PostgreSQL / doimiy saqlash
