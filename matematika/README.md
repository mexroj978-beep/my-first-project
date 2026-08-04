# MATEMATIKA — Maktab matematika to‘garagi

Mas’ul **algebra, geometriya, trigonometriya, statistika va olimpiada** mashg‘ulotlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy matematika dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **algebra**, **geometriya**, **trigonometriya**, **statistika**, **olimpiada**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha matematika mashg‘ulotlari
- Demo idora: `7AMATE`

## Ishga tushirish

```bash
python matematika/start.py
```

Brauzer: **http://localhost:14700**

## Testlar

```bash
python -m pytest matematika/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali matematika mashg‘uloti e’lonlari
- Olimpiada ballari va natijalar
- PostgreSQL / doimiy saqlash
