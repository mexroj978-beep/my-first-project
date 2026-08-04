# ASTRONOMIYA — Maktab astronomiya to‘garagi

Mas’ul **sayyora, yulduz, teleskop, osmon kuzatuvi va olimpiada** mashg‘ulotlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy astronomiya dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **sayyora**, **yulduz**, **teleskop**, **osmon**, **olimpiada**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha astronomiya mashg‘ulotlari
- Demo idora: `7AASTR`

## Ishga tushirish

```bash
python astronomiya/start.py
```

Brauzer: **http://localhost:14900**

## Testlar

```bash
python -m pytest astronomiya/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali astronomiya mashg‘uloti e’lonlari
- Kuzatuv kechalari uchun ob-havo eslatmasi
- PostgreSQL / doimiy saqlash
