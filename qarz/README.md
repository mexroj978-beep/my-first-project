# QARZ — Maktab o‘quv qarzdorligi

O‘qituvchi yoki mas’ul o‘quvchilarning **qarzdorligi**ni (nazorat, imtihon, uy vazifa) yuritadi; idora kodi orqali holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy qarzdorlik dasturi: muddat, turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Qarz yozuvi qo‘shish / o‘chirish
- Holatni almashtirish: **ochiq** ↔ **topshirildi** ↔ **tekshirilmoqda** ↔ **yopildi** ↔ **bekor**
- Turi: **nazorat**, **imtihon**, **uy_vazifa**, **amaliy**, **ogzaki**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AQARZ`

## Ishga tushirish

```bash
python qarz/start.py
```

Brauzer: **http://localhost:12100**

## Testlar

```bash
python -m pytest qarz/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali muddat eslatmasi
- Ota-ona uchun ochiq havola
- PostgreSQL / doimiy saqlash
