# NAVBAT — Maktab navbatchiligi

Tarbiyachi yoki navbatchi o‘qituvchi o‘quvchi navbatlarini belgilaydi; ota-ona **idora kodi** orqali kim qachon qayerda turishini ko‘radi.

Maktab Xabarnoma va boshqa mini-dasturlar yoniga mos oddiy navbatchilik jurnali.

## Imkoniyatlar

- Xodim ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Navbat qo‘shish / o‘chirish
- Holatni almashtirish: **rejalashtirilgan** ↔ **faol** ↔ **bajarildi** ↔ **ozgartirildi** ↔ **bekor**
- Postlar: **kirish**, **koridor**, **oshxona**, **hovli**, **kutubxona**, **boshqa**
- Smena: **ertalab**, **kunlik**, **kechki**
- Ochiq sahifa: idora kodi bo‘yicha navbatlar
- Demo idora: `7ANAVB`

## Ishga tushirish

```bash
python navbat/start.py
```

Brauzer: **http://localhost:9800**

## Testlar

```bash
python -m pytest navbat/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali ota-onaga bugungi navbat xabari
- PostgreSQL / doimiy saqlash
- Haftalik takrorlanuvchi jadval
