# YORDAM — Maktab o‘quv yordami

Fan bo‘yicha yordam, uy vazifasi, imtihonga tayyorgarlik va mentor sessiyalarini yuritish: mas’ul mashg‘ulot qo‘shadi, ota-ona **idora kodi** orqali sana, tutar va holatni ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy o‘quv yordami jurnali (psixolog maslahati emas — fan, uy vazifa, imtihon va mentor).

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tasdiqlangan** ↔ **otkazildi** ↔ **qoldirildi** ↔ **bekor**
- Turi: **fan**, **uy_vazifa**, **imtihon**, **nutq**, **mentor**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AYRDM`

## Ishga tushirish

```bash
python yordam/start.py
```

Brauzer: **http://localhost:10600**

## Testlar

```bash
python -m pytest yordam/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali yaqinlashayotgan mashg‘ulot xabari
- PostgreSQL / doimiy saqlash
- O‘quvchi yozilishi va joylar soni
