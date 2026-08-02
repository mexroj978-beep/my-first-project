# DARSLIK — Maktab darsliklari

Mas’ul darslik berish/qaytarish qaydlarini yozadi va holatini yangilaydi, ota-ona **idora kodi** orqali kitob, sinf va holatni ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy darsliklar dasturi: berish, qaytarish, yetishmovchilik, zararlangan va buyurtma qaydlari.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Qayd qo‘shish / o‘chirish
- Holatni almashtirish: **yangi** ↔ **omborda** ↔ **berildi** ↔ **qaytarildi** ↔ **yetishmaydi**
- Turi: **berish**, **qaytarish**, **yetishmovchilik**, **zararlangan**, **buyurtma**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7ADRSK`

## Ishga tushirish

```bash
python darslik/start.py
```

Brauzer: **http://localhost:10900**

## Testlar

```bash
python -m pytest darslik/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali yangi qayd xabari
- PostgreSQL / doimiy saqlash
- Ota-ona o‘zi kitob so‘rovi yuborishi
