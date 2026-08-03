# ROBOT — Maktab robototexnikasi

Mas’ul **yig‘ish, kodlash, musobaqa, namoyish va dars** robototexnika tadbirlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy robototexnika dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Tadbir qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **yigish**, **kod**, **musobaqa**, **namoyish**, **dars**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha robototexnika tadbirlari
- Demo idora: `7AROBT`

## Ishga tushirish

```bash
python robot/start.py
```

Brauzer: **http://localhost:13600**

## Testlar

```bash
python -m pytest robot/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali musobaqa e’lonlari
- Jamoa ballari / natijalar jadvali
- PostgreSQL / doimiy saqlash
