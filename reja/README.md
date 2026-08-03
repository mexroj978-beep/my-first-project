# REJA — Maktab dars rejalari

O‘qituvchi dars rejalariini yuritadi; ota-ona yoki o‘quvchi **idora kodi** orqali jadvalni ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy dars reja dasturi: sana, vaqt, turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Dars reja qo‘shish / o‘chirish
- Holatni almashtirish: **kutilmoqda** ↔ **tasdiqlandi** ↔ **otkazildi** ↔ **kechikdi** ↔ **bekor**
- Turi: **dars**, **takror**, **laboratoriya**, **integratsiya**, **mustaqil**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AREJA`

## Ishga tushirish

```bash
python reja/start.py
```

Brauzer: **http://localhost:11700**

## Testlar

```bash
python -m pytest reja/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali dars eslatmasi
- Fayl / material biriktirish
- PostgreSQL / doimiy saqlash
