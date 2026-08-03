# NAZORAT — Maktab nazorat ishlari

O‘qituvchi nazorat ishlarini yuritadi; ota-ona yoki o‘quvchi **idora kodi** orqali jadvalni ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy nazorat dasturi: sana, vaqt, turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Nazorat qo‘shish / o‘chirish
- Holatni almashtirish: **kutilmoqda** ↔ **ochiq** ↔ **topshirildi** ↔ **baholandi** ↔ **bekor**
- Turi: **yozma**, **ogzaki**, **test**, **amaliy**, **diagnostika**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7ANZRT`

## Ishga tushirish

```bash
python nazorat/start.py
```

Brauzer: **http://localhost:11600**

## Testlar

```bash
python -m pytest nazorat/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali nazorat eslatmasi
- Ball / natija biriktirish
- PostgreSQL / doimiy saqlash
