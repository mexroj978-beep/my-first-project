# KIMYO — Maktab kimyo to‘garagi

Mas’ul **reaksiya, eritma, organik, anorganik va tajriba** mashg‘ulotlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy kimyo dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **reaksiya**, **eritma**, **organik**, **anorganik**, **tajriba**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha kimyo mashg‘ulotlari
- Demo idora: `7AKIMY`

## Ishga tushirish

```bash
python kimyo/start.py
```

Brauzer: **http://localhost:14500**

## Testlar

```bash
python -m pytest kimyo/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali kimyo mashg‘uloti e’lonlari
- Lab xavfsizlik checklisti
- PostgreSQL / doimiy saqlash
