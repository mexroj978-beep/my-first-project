# SHAXMAT — Maktab shaxmati

Mas’ul **turnir, blits, tezkor, klassik va dars** shaxmat tadbirlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy shaxmat dasturi: sana, tur va o‘yin holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Tadbir qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **mashq** ↔ **elon** ↔ **oyin** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **turnir**, **blits**, **tezkor**, **klassik**, **dars**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha shaxmat tadbirlari
- Demo idora: `7ASHXM`

## Ishga tushirish

```bash
python shaxmat/start.py
```

Brauzer: **http://localhost:13500**

## Testlar

```bash
python -m pytest shaxmat/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali turnir e’lonlari
- Natijalar jadvali / Elo hisobi
- PostgreSQL / doimiy saqlash
