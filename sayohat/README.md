# SAYOHAT — Maktab ekskursiyalari

Maktab sayohatlari va ekskursiyalarini yuritish: mas’ul reja qo‘shadi, ota-ona **idora kodi** orqali joy, sana va holatni ko‘radi.

Maktab Xabarnoma va TADBIR yoniga mos oddiy sayohat jurnali.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Sayohat qo‘shish / o‘chirish
- Holatni almashtirish: **rejalashtirilgan** ↔ **ochiq** ↔ **ketdi** ↔ **qaytdi** ↔ **bekor**
- Turi: **muzey**, **tabiat**, **teatr**, **sport**, **kasbiy**, **shahar**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7ASYHT`

## Ishga tushirish

```bash
python sayohat/start.py
```

Brauzer: **http://localhost:10100**

## Testlar

```bash
python -m pytest sayohat/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali yaqinlashayotgan sayohat xabari
- PostgreSQL / doimiy saqlash
- Ota-ona rozilik (consent) belgilari
