# EKOLOGIYA — Maktab ekologiyasi

Mas’ul **tozalash, ekish, monitoring, aksiya va dars** tadbirlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy ekologiya dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Tadbir qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **tozalash**, **ekish**, **monitoring**, **aksiya**, **dars**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ekologiya tadbirlari
- Demo idora: `7AEKOL`

## Ishga tushirish

```bash
python ekologiya/start.py
```

Brauzer: **http://localhost:13800**

## Testlar

```bash
python -m pytest ekologiya/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali aksiya e’lonlari
- Hovli / bog‘ xaritasida nuqtalar
- PostgreSQL / doimiy saqlash
