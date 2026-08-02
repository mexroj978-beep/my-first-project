# TAKVIM — Maktab o‘quv taqvimi

Mas’ul ta’til, bayram, chorak va muhim sanalarni yozadi, ota-ona **idora kodi** orqali o‘quv taqvimini ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy taqvim dasturi: ta’til, bayram, chorak, imtihon davri va yig‘ilishlar.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Qayd qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **elon** ↔ **davom** ↔ **otdi** ↔ **bekor**
- Turi: **tatil**, **bayram**, **chorak**, **imtihon**, **yigilish**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7ATKVM`

## Ishga tushirish

```bash
python takvim/start.py
```

Brauzer: **http://localhost:11100**

## Testlar

```bash
python -m pytest takvim/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali yangi sana xabari
- PostgreSQL / doimiy saqlash
- Ota-ona eslatma belgilashi
