# ARIZA — Maktab arizalari

Mas’ul arizalarni yozadi va holatini yangilaydi, ota-ona **idora kodi** orqali ariza turi, sana va javobni ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy arizalar dasturi: guvohnoma, ma’lumotnoma, ta’til, ko‘chirish va boshqa so‘rovlar.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Ariza qo‘shish / o‘chirish
- Holatni almashtirish: **yangi** ↔ **ko‘rilmoqda** ↔ **tasdiqlangan** ↔ **rad** ↔ **bajarildi**
- Turi: **guvohnoma**, **ma’lumotnoma**, **ko‘chirish**, **ta’til**, **shartnoma**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7ARIZA`

## Ishga tushirish

```bash
python ariza/start.py
```

Brauzer: **http://localhost:10800**

## Testlar

```bash
python -m pytest ariza/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali holat o‘zgarishi xabari
- PostgreSQL / doimiy saqlash
- Ota-ona o‘zi ariza yuborishi
