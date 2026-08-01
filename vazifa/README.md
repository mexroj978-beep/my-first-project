# VAZIFA — Maktab uy vazifalari

O‘qituvchi sinf yaratadi va vazifa joylaydi; ota-ona / o‘quvchi **sinf kodi** orqali ko‘radi.

Maktab Xabarnoma ekotizimiga mos oddiy vosita: turniket xabarnomasi bor — endi uy vazifasi ham bir joyda.

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi (demo token)
- Sinf yaratish + ulashiladigan kod
- Fan, mavzu, tavsif, muddat bilan vazifa joylash
- Ota-ona sahifasi: kod bo‘yicha ochiq ko‘rish
- Demo sinf: `7ADEMO`

## Ishga tushirish

```bash
python vazifa/start.py
```

Brauzer: **http://localhost:8200**

## Testlar

```bash
python -m pytest vazifa/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali ota-onalarga vazifa xabari
2. PostgreSQL saqlash
3. Maktab Xabarnoma ota-ona akkaunti bilan bog‘lash
