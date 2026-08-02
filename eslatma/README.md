# ESLATMA — Maktab eslatmalari

Mas’ul dars, yig‘ilish, hujjat va boshqa eslatmalarni yozadi, ota-ona **idora kodi** orqali eslatmalarni ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy eslatma dasturi: muddat, turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Eslatma qo‘shish / o‘chirish
- Holatni almashtirish: **kutilmoqda** ↔ **yuborildi** ↔ **oqildi** ↔ **bajarildi** ↔ **bekor**
- Turi: **dars**, **yigilish**, **hujjat**, **tibbiy**, **tadbir**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AESLT`

## Ishga tushirish

```bash
python eslatma/start.py
```

Brauzer: **http://localhost:11300**

## Testlar

```bash
python -m pytest eslatma/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali eslatma xabari
- Ota-ona «o‘qildi» belgilashi
- PostgreSQL / doimiy saqlash
