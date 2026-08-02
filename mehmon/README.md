# MEHMON — Maktab mehmonlari

Mas’ul mehmon kirish/chiqish qaydlarini yozadi va holatini yangilaydi, ota-ona **idora kodi** orqali kim kelganini va holatni ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy qabulxona dasturi: ota-ona, mehmon, yetkazuvchi, tekshiruvchi va hamkor tashriflari.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Qayd qo‘shish / o‘chirish
- Holatni almashtirish: **kutilmoqda** ↔ **kirgan** ↔ **ichida** ↔ **chiqgan** ↔ **rad**
- Turi: **otaona**, **mehmon**, **yetkazuvchi**, **tekshiruvchi**, **hamkor**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AMEHN`

## Ishga tushirish

```bash
python mehmon/start.py
```

Brauzer: **http://localhost:11000**

## Testlar

```bash
python -m pytest mehmon/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali yangi tashrif xabari
- PostgreSQL / doimiy saqlash
- Mehmon o‘zi oldindan yozilishi
