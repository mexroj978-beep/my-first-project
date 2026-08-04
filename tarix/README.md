# TARIX — Maktab tarix to‘garagi

Mas’ul **ma’ruza, muzey, hujjat, biografiya va xarita** mashg‘ulotlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy tarix dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **maruza**, **muzey**, **hujjat**, **biografiya**, **xarita**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha tarix mashg‘ulotlari
- Demo idora: `7ATARX`

## Ishga tushirish

```bash
python tarix/start.py
```

Brauzer: **http://localhost:14200**

## Testlar

```bash
python -m pytest tarix/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali tarix mashg‘uloti e’lonlari
- Chronologiya / davrlar bo‘yicha filtr
- PostgreSQL / doimiy saqlash
