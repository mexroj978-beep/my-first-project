# SOROV — Maktab so‘rovnomalari

Mas’ul ota-ona, o‘quvchi va o‘qituvchi so‘rovlarini yuritadi; ota-ona yoki jamoa **idora kodi** orqali so‘rovnomalarni ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy so‘rovnoma dasturi: sana, vaqt, turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- So‘rov qo‘shish / o‘chirish
- Holatni almashtirish: **kutilmoqda** ↔ **faol** ↔ **yopildi** ↔ **natija** ↔ **bekor**
- Turi: **ota_ona**, **oquvchi**, **oqituvchi**, **sifat**, **tanlov**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7ASORV`

## Ishga tushirish

```bash
python sorov/start.py
```

Brauzer: **http://localhost:11500**

## Testlar

```bash
python -m pytest sorov/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali so‘rov eslatmasi
- Onlayn ovoz berish / javob yig‘ish
- PostgreSQL / doimiy saqlash
