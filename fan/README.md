# FAN — Maktab fan to‘garagi

Mas’ul **tajriba, seminar, ko‘rgazma, ekspeditsiya va dars** tadbirlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy fan dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Tadbir qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **tajriba**, **seminar**, **korgazma**, **ekspeditsiya**, **dars**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha fan tadbirlari
- Demo idora: `7AFANS`

## Ishga tushirish

```bash
python fan/start.py
```

Brauzer: **http://localhost:14000**

## Testlar

```bash
python -m pytest fan/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali fan tadbiri e’lonlari
- Tajriba xavfsizlik qoidalari checklisti
- PostgreSQL / doimiy saqlash
