# IMTIHON — Maktab imtihon jadvali

O‘qituvchi imtihonlarni doskaga qo‘shadi; ota-ona / o‘quvchi **doska kodi** orqali sana, fan, tur va xonani ko‘radi.

Maktab Xabarnoma, VAZIFA, BAHO, ESKIZ, YOQLAMA, XABAR, OVQAT va KITOB yoniga mos oddiy imtihon doskasi.

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi (demo token)
- Imtihon doskasi yaratish (ulashiladigan kod)
- Imtihon qo‘shish / o‘chirish
- Holatni almashtirish: **rejalashtirilgan** ↔ **yakunlangan**
- Turlar: **yozma**, **og‘zaki**, **test**, **amaliy**
- Ota-ona sahifasi: doska kodi bo‘yicha jadval
- Demo doska: `7AIMTN`

## Ishga tushirish

```bash
python imtihon/start.py
```

Brauzer: **http://localhost:8900**

## Testlar

```bash
python -m pytest imtihon/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali eslatma (ertaga imtihon)
2. PostgreSQL saqlash
3. Natijalar / ball qo‘shish
4. Sinf bo‘yicha filtr
