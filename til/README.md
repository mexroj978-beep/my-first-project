# TIL — Maktab til to‘garagi

Mas’ul **suhbat, grammatika, lug‘at, o‘qish va tinglash** mashg‘ulotlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy til dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **suhbat**, **grammatika**, **lugat**, **oqish**, **tinglash**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha til mashg‘ulotlari
- Demo idora: `7ATILL`

## Ishga tushirish

```bash
python til/start.py
```

Brauzer: **http://localhost:14100**

## Testlar

```bash
python -m pytest til/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali til mashg‘uloti e’lonlari
- So‘zlar banki / lug‘at kartochkalari
- PostgreSQL / doimiy saqlash
