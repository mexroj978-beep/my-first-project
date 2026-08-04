# INFORMATIKA — Maktab informatika to‘garagi

Mas’ul **dasturlash, algoritm, web, tarmoq va olimpiada** mashg‘ulotlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy informatika dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **dasturlash**, **algoritm**, **web**, **tarmoq**, **olimpiada**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha informatika mashg‘ulotlari
- Demo idora: `7AINFT`

## Ishga tushirish

```bash
python informatika/start.py
```

Brauzer: **http://localhost:14800**

## Testlar

```bash
python -m pytest informatika/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali informatika mashg‘uloti e’lonlari
- Kod yuborish va tekshirish
- PostgreSQL / doimiy saqlash
