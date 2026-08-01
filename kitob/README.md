# KITOB — Maktab kutubxonasi

Kutubxonachi kitoblarni katalogga qo‘shadi; ota-ona / o‘quvchi **kutubxona kodi** orqali mavjud va band kitoblarni ko‘radi.

Maktab Xabarnoma, VAZIFA, BAHO, ESKIZ, YOQLAMA, XABAR va OVQAT yoniga mos oddiy kutubxona doskasi.

## Imkoniyatlar

- Kutubxonachi ro‘yxatdan o‘tishi (demo token)
- Kutubxona yaratish (ulashiladigan kod)
- Kitob qo‘shish / o‘chirish
- Holatni almashtirish: **mavjud** ↔ **band**
- Janrlar: **badiiy**, **darslik**, **ilmiy**, **bolalar**
- Ota-ona sahifasi: kutubxona kodi bo‘yicha katalog
- Demo kutubxona: `7AKITB`

## Ishga tushirish

```bash
python kitob/start.py
```

Brauzer: **http://localhost:8800**

## Testlar

```bash
python -m pytest kitob/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali yangi kitob / muddat xabari
2. PostgreSQL saqlash
3. O‘quvchi bo‘yicha bron qilish
4. ISBN / barcode skaner
