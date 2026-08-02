# TOLOV — Maktab to‘lovlari

Mas’ul kontrakt, ovqat, transport va boshqa to‘lovlarni yozadi, ota-ona **idora kodi** orqali to‘lov holatini ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy to‘lov dasturi: muddat, summa, turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- To‘lov qo‘shish / o‘chirish
- Holatni almashtirish: **kutilmoqda** ↔ **qisman** ↔ **tolangan** ↔ **muddati_otgan** ↔ **bekor**
- Turi: **kontrakt**, **ovqat**, **transport**, **forma**, **dars**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7ATLOV`

## Ishga tushirish

```bash
python tolov/start.py
```

Brauzer: **http://localhost:11200**

## Testlar

```bash
python -m pytest tolov/server/tests -q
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
- Click / Payme to‘lov havolasi
- PostgreSQL / doimiy saqlash
