# VIKTORINA — Maktab viktorinalari

Mas’ul **fan, umumiy bilim va tillar** bo‘yicha viktorinalarni yuritadi; idora kodi orqali jadvalni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy viktorina dasturi: sana, turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Viktorina yozuvi qo‘shish / o‘chirish
- Holatni almashtirish: **e’lon** ↔ **ro‘yxat** ↔ **o‘tkazilmoqda** ↔ **yakunlandi** ↔ **natija** ↔ **bekor**
- Turi: **fan**, **umumiy**, **tillar**, **olimpiada**, **bilim**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AVIKT`

## Ishga tushirish

```bash
python viktorina/start.py
```

Brauzer: **http://localhost:12300**

## Testlar

```bash
python -m pytest viktorina/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali viktorina eslatmasi
- Oddiy ball / javoblar moduli
- PostgreSQL / doimiy saqlash
