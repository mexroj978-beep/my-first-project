# LOYIHA — Maktab o‘quv loyihalari

Mas’ul **ilmiy, ijodiy, texnik, ijtimoiy va fan** loyihalarini yuritadi; idora kodi orqali loyihalar ro‘yxatini ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy loyiha dasturi: sana, turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Loyiha qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **jarayonda** ↔ **himoya** ↔ **baholangan** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Turi: **ilmiy**, **ijodiy**, **texnik**, **ijtimoiy**, **fan**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7ALYHA`

## Ishga tushirish

```bash
python loyiha/start.py
```

Brauzer: **http://localhost:12600**

## Testlar

```bash
python -m pytest loyiha/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali loyiha e’lonlari
- Himoya sanasi eslatmalari
- PostgreSQL / doimiy saqlash
