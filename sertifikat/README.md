# SERTIFIKAT — Maktab guvohnomalari

Ota-ona yoki o‘quvchi guvohnoma so‘raydi; mas’ul **idora kodi** orqali arizalar, turi va holatni yuritadi.

Maktab Xabarnoma oilasiga mos oddiy sertifikat / guvohnoma buyurtma dasturi: sana, hujjat turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Guvohnoma arizasi qo‘shish / o‘chirish
- Holatni almashtirish: **kutilmoqda** ↔ **tayyorlanmoqda** ↔ **tayyor** ↔ **berildi** ↔ **bekor**
- Turi: **oqish**, **baho**, **tugatish**, **tavsiya**, **sport**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7ASRTF`

## Ishga tushirish

```bash
python sertifikat/start.py
```

Brauzer: **http://localhost:11900**

## Testlar

```bash
python -m pytest sertifikat/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali tayyorlik eslatmasi
- PDF shablon / chop etish
- PostgreSQL / doimiy saqlash
