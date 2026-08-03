# STIPENDIYA — Maktab stipendiyalari

Mas’ul **akademik, sport, ijtimoiy va ijodiy** stipendiyalarni yuritadi; idora kodi orqali arizalar ro‘yxatini ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy stipendiya dasturi: sana, turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Stipendiya arizasi qo‘shish / o‘chirish
- Holatni almashtirish: **qabul** ↔ **ko‘rib chiqilmoqda** ↔ **tasdiqlangan** ↔ **berilgan** ↔ **rad** ↔ **arxiv** ↔ **bekor**
- Turi: **akademik**, **sport**, **ijtimoiy**, **ijodiy**, **maxsus**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7ASTPD`

## Ishga tushirish

```bash
python stipendiya/start.py
```

Brauzer: **http://localhost:12500**

## Testlar

```bash
python -m pytest stipendiya/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali stipendiya e’lonlari
- Ball / mezon avtomatik hisoblash
- PostgreSQL / doimiy saqlash
