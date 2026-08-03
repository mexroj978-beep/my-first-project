# KINO — Maktab kinoteatri

Mas’ul **badiiy, hujjatli, animatsiya, ilmiy va tarbiyaviy** film seanslari jadvalini yuritadi; idora kodi orqali afisha va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy kinoteatr dasturi: sana, janr va seans holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Seans qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlash** ↔ **elon** ↔ **seans** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Janr: **badiiy**, **hujjatli**, **animatsiya**, **ilmiy**, **tarbiyaviy**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha afisha
- Demo idora: `7AKINO`

## Ishga tushirish

```bash
python kino/start.py
```

Brauzer: **http://localhost:13100**

## Testlar

```bash
python -m pytest kino/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali seans e’lonlari
- Afisha PDF / chipta ro‘yxati
- PostgreSQL / doimiy saqlash
