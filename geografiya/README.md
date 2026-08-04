# GEOGRAFIYA — Maktab geografiya to‘garagi

Mas’ul **xarita, iqlim, relyef, mamlakat va ekskursiya** mashg‘ulotlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy geografiya dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **xarita**, **iqlim**, **relyef**, **mamlakat**, **ekskursiya**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha geografiya mashg‘ulotlari
- Demo idora: `7AGEOG`

## Ishga tushirish

```bash
python geografiya/start.py
```

Brauzer: **http://localhost:14300**

## Testlar

```bash
python -m pytest geografiya/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali geografiya mashg‘uloti e’lonlari
- Mintaqa / qit’a bo‘yicha filtr
- PostgreSQL / doimiy saqlash
