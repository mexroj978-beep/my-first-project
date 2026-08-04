# IQTISOD — Maktab iqtisod to‘garagi

Mas’ul **byudjet, tadbirkorlik, bozor, investitsiya va olimpiada** mashg‘ulotlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy iqtisod dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **byudjet**, **tadbirkor**, **bozor**, **investitsiya**, **olimpiada**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha iqtisod mashg‘ulotlari
- Demo idora: `7AIQTD`

## Ishga tushirish

```bash
python iqtisod/start.py
```

Brauzer: **http://localhost:15100**

## Testlar

```bash
python -m pytest iqtisod/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali iqtisod e’lonlari
- Mini-biznes loyihalari va byudjet hisobi
- PostgreSQL / doimiy saqlash
