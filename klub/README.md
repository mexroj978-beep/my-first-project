# KLUB — Maktab to‘garaklari

Koordinator to‘garaklar katalogini joylaydi; ota-ona / o‘quvchi **katalog kodi** orqali kun, vaqt, xona va ochiq joylarni ko‘radi.

Maktab Xabarnoma, VAZIFA, BAHO, ESKIZ, YOQLAMA, XABAR, OVQAT, KITOB, IMTIHON, TADBIR va AVTOBUS yoniga mos oddiy to‘garaklar jadvali.

## Imkoniyatlar

- Koordinator ro‘yxatdan o‘tishi (demo token)
- Katalog yaratish (ulashiladigan kod)
- To‘garak qo‘shish / o‘chirish
- Holatni almashtirish: **ochiq** ↔ **yopiq**
- Turlar: **sport**, **fan**, **san’at**, **til**, **texnika**
- Kunlar: dushanba–shanba
- Ota-ona sahifasi: katalog kodi bo‘yicha to‘garaklar
- Demo katalog: `7AKLUB`

## Ishga tushirish

```bash
python klub/start.py
```

Brauzer: **http://localhost:9200**

## Testlar

```bash
python -m pytest klub/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali yangi to‘garak xabari
2. PostgreSQL saqlash
3. Onlayn yozilish / joy band qilish
4. Ota-ona sevimli to‘garagini belgilash
