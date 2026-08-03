# OMBOR — Maktab ombori

O‘qituvchi yoki mas’ul ombordan jihoz/ta’minot so‘raydi; omborchi **idora kodi** orqali buyurtmalar, turi va holatni yuritadi.

Maktab Xabarnoma oilasiga mos oddiy ombor buyurtma dasturi: sana, mahsulot turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Ombor buyurtmasi qo‘shish / o‘chirish
- Holatni almashtirish: **kutilmoqda** ↔ **tayyorlanmoqda** ↔ **tayyor** ↔ **berildi** ↔ **bekor**
- Turi: **daftar**, **yozuv**, **jihoz**, **texnika**, **sport**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AOMBR`

## Ishga tushirish

```bash
python ombor/start.py
```

Brauzer: **http://localhost:12000**

## Testlar

```bash
python -m pytest ombor/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali tayyorlik eslatmasi
- Ombor qoldiq / inventar hisobi
- PostgreSQL / doimiy saqlash
