# REYTING — Maktab o‘quv reytingi

Mas’ul **sinf, fan, parallel va maktab** bo‘yicha o‘quv reytinglarini yuritadi; idora kodi orqali jadvalni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy reyting dasturi: sana, turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Reyting yozuvi qo‘shish / o‘chirish
- Holatni almashtirish: **yig‘ilmoqda** ↔ **hisoblanmoqda** ↔ **e’lon** ↔ **tasdiqlangan** ↔ **arxiv** ↔ **bekor**
- Turi: **sinf**, **fan**, **parallel**, **maktab**, **olimpiada**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7ARYTG`

## Ishga tushirish

```bash
python reyting/start.py
```

Brauzer: **http://localhost:12400**

## Testlar

```bash
python -m pytest reyting/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali reyting e’lonlari
- Ball / o‘rin avtomatik hisoblash
- PostgreSQL / doimiy saqlash
