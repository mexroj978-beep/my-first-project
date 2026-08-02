# XONA — Maktab xonalari bandligi

Mas’ul kompyuter xonasi, sport zali, akt zal va boshqa xonalarni bron qiladi; o‘qituvchi yoki ota-ona **idora kodi** orqali bandlikni ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy xona bronlash dasturi: sana, vaqt, turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Bron qo‘shish / o‘chirish
- Holatni almashtirish: **kutilmoqda** ↔ **tasdiqlandi** ↔ **band** ↔ **tugadi** ↔ **bekor**
- Turi: **kompyuter**, **sport**, **akt**, **laboratoriya**, **kutubxona**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AXONA`

## Ishga tushirish

```bash
python xona/start.py
```

Brauzer: **http://localhost:11400**

## Testlar

```bash
python -m pytest xona/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali bron tasdiqi
- Bir xil xona+vaqt uchun avtomatik to‘qnashuv
- PostgreSQL / doimiy saqlash
