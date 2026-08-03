# OVOZ — Maktab ovoz berish

Mas’ul o‘quvchi kengashi **saylovlari** va ovoz berishlarni yuritadi; idora kodi orqali ovozlar ro‘yxatini ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy ovoz berish dasturi: sana, turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Ovoz yozuvi qo‘shish / o‘chirish
- Holatni almashtirish: **tayyorlanmoqda** ↔ **faol** ↔ **yakunlandi** ↔ **natija** ↔ **bekor**
- Turi: **kengash**, **rais**, **taklif**, **byudjet**, **tadbir**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AOVOZ`

## Ishga tushirish

```bash
python ovoz/start.py
```

Brauzer: **http://localhost:12200**

## Testlar

```bash
python -m pytest ovoz/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali ovoz eslatmasi
- Oddiy ovoz hisoblash / natija foizi
- PostgreSQL / doimiy saqlash
