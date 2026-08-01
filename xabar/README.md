# XABAR — Maktab e'lonlari

O‘qituvchi e'lon joylaydi; ota-ona / o‘quvchi **doska kodi** orqali yig‘ilish, ta'til, tadbir va muhim xabarlarni ko‘radi.

Maktab Xabarnoma, VAZIFA, BAHO, ESKIZ va YOQLAMA yoniga mos oddiy e'lon doskasi.

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi (demo token)
- Doska yaratish (ulashiladigan kod)
- E'lon joylash / o‘chirish / pinlash
- Turlar: **umumiy**, **tadbir**, **ta'til**, **muhim**
- Ota-ona sahifasi: doska kodi bo‘yicha e'lonlar
- Demo doska: `7AXABR`

## Ishga tushirish

```bash
python xabar/start.py
```

Brauzer: **http://localhost:8600**

## Testlar

```bash
python -m pytest xabar/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali yangi e'lon xabari
2. PostgreSQL saqlash
3. Maktab bo‘yicha umumiy doska
4. Rasm / fayl biriktirish
