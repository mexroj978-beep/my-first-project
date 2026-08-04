# HUQUQ — Maktab huquq to‘garagi

Mas’ul **konstitusiya, huquqlar, sud o‘yini, qonun va olimpiada** mashg‘ulotlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy huquq dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **konstitusiya**, **huquqlar**, **sud**, **qonun**, **olimpiada**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha huquq mashg‘ulotlari
- Demo idora: `7AHUQQ`

## Ishga tushirish

```bash
python huquq/start.py
```

Brauzer: **http://localhost:15200**

## Testlar

```bash
python -m pytest huquq/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali huquq e’lonlari
- Sud o‘yini rollari va baholash
- PostgreSQL / doimiy saqlash
