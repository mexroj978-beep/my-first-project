# ALBOM — Maktab foto albomi

Mas’ul **bayram, sport, dars, tadbir va bitiruv** surat to‘plamlarini yuritadi; idora kodi orqali albomlar ro‘yxatini ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy foto albom dasturi: sana, rubrika va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Albom qo‘shish / o‘chirish
- Holatni almashtirish: **yigish** ↔ **tanlov** ↔ **tasdiq** ↔ **nashr** ↔ **arxiv** ↔ **bekor**
- Rubrika: **bayram**, **sport**, **dars**, **tadbir**, **bitiruv**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AALBM`

## Ishga tushirish

```bash
python albom/start.py
```

Brauzer: **http://localhost:12800**

## Testlar

```bash
python -m pytest albom/server/tests -q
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
- Albom PDF / galereya eksporti
- PostgreSQL / doimiy saqlash
