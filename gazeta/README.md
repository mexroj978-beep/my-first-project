# GAZETA — Maktab gazetasi

Mas’ul **yangilik, intervyu, sport, ijod va fan** maqolalarini yuritadi; idora kodi orqali nashrlar ro‘yxatini ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy gazeta dasturi: sana, rubrika va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Maqola qo‘shish / o‘chirish
- Holatni almashtirish: **qoralama** ↔ **tahrir** ↔ **tasdiq** ↔ **chop** ↔ **arxiv** ↔ **bekor**
- Rubrika: **yangilik**, **intervyu**, **sport**, **ijod**, **fan**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AGZTA`

## Ishga tushirish

```bash
python gazeta/start.py
```

Brauzer: **http://localhost:12700**

## Testlar

```bash
python -m pytest gazeta/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali nashr e’lonlari
- Chop etilgan son PDF eksporti
- PostgreSQL / doimiy saqlash
