# KASB — Maktab kasbiy yo‘naltirish

Kasb tanlash uchrashuvlari, seminarlar va universitet kunlarini yuritish: mas’ul tadbir qo‘shadi, ota-ona **idora kodi** orqali sana, yo‘naltiruvchi va holatni ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy kasbiy yo‘naltirish jurnali (psixolog maslahati emas — kasb yarmarkasi, universitet va amaliyot).

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Tadbir qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tasdiqlangan** ↔ **otkazildi** ↔ **qoldirildi** ↔ **bekor**
- Turi: **uchrashuv**, **seminar**, **yarmarka**, **universitet**, **amaliyot**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AKASB`

## Ishga tushirish

```bash
python kasb/start.py
```

Brauzer: **http://localhost:10500**

## Testlar

```bash
python -m pytest kasb/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali yaqinlashayotgan tadbir xabari
- PostgreSQL / doimiy saqlash
- Ro‘yxatdan o‘tish (o‘quvchi yozilishi) va joylar soni
