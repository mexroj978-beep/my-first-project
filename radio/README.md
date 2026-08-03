# RADIO — Maktab radiosi

Mas’ul **yangilik, musiqa, intervyu, sport va dars** efirlari jadvalini yuritadi; idora kodi orqali dasturlar ro‘yxatini ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy radio dasturi: sana, rubrika va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Efir qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlash** ↔ **efir** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Rubrika: **yangilik**, **musiqa**, **intervyu**, **sport**, **dars**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7ARADI`

## Ishga tushirish

```bash
python radio/start.py
```

Brauzer: **http://localhost:12900**

## Testlar

```bash
python -m pytest radio/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali efir e’lonlari
- Audio arxiv / podcast eksporti
- PostgreSQL / doimiy saqlash
