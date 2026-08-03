# TEATR — Maktab teatri

Mas’ul **drama, komediya, musiqiy, ertak va she’riy** spektakllar jadvalini yuritadi; idora kodi orqali afisha va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy teatr dasturi: sana, janr va sahna holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Spektakl qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **mashq** ↔ **prova** ↔ **spektakl** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Janr: **drama**, **komediya**, **musiqiy**, **ertak**, **sheriy**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha afisha
- Demo idora: `7ATETR`

## Ishga tushirish

```bash
python teatr/start.py
```

Brauzer: **http://localhost:13000**

## Testlar

```bash
python -m pytest teatr/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali spektakl e’lonlari
- Afisha PDF / chipta ro‘yxati
- PostgreSQL / doimiy saqlash
