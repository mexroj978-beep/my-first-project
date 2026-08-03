# RAQS — Maktab raqsi

Mas’ul **milliy, zamonaviy, klassik, balet va xalq** raqs mashqlarini yuritadi; idora kodi orqali afisha va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy raqs dasturi: sana, tur va ijro holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Tadbir qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **mashq** ↔ **elon** ↔ **ijro** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **milliy**, **zamonaviy**, **klassik**, **balet**, **xalq**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha raqs tadbirlari
- Demo idora: `7ARAQS`

## Ishga tushirish

```bash
python raqs/start.py
```

Brauzer: **http://localhost:13400**

## Testlar

```bash
python -m pytest raqs/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali kontsert / chiqish e’lonlari
- Afisha PDF / ishtirokchilar ro‘yxati
- PostgreSQL / doimiy saqlash
