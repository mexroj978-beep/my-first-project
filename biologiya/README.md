# BIOLOGIYA — Maktab biologiya to‘garagi

Mas’ul **hujayra, o‘simlik, hayvon, anatomiya va tajriba** mashg‘ulotlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy biologiya dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **hujayra**, **osimlik**, **hayvon**, **anatomiya**, **tajriba**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha biologiya mashg‘ulotlari
- Demo idora: `7ABIOL`

## Ishga tushirish

```bash
python biologiya/start.py
```

Brauzer: **http://localhost:14400**

## Testlar

```bash
python -m pytest biologiya/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali biologiya mashg‘uloti e’lonlari
- Mikroskop kuzatuvlari / foto galereya
- PostgreSQL / doimiy saqlash
