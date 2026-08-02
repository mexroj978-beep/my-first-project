# MASLAHAT — Maktab psixolog maslahatlari

Maktab psixolog / maslahat uchrashuvlarini yuritish: mas’ul slot qo‘shadi, ota-ona **idora kodi** orqali mavzu, sana va holatni ko‘radi.

Maktab Xabarnoma va SHIFO yoniga mos oddiy maslahat jurnali (tibbiy punkt emas — suhbat va qo‘llab-quvvatlash).

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Maslahat qo‘shish / o‘chirish
- Holatni almashtirish: **navbatda** ↔ **tasdiqlangan** ↔ **bo‘ldi** ↔ **qoldirildi** ↔ **bekor**
- Turi: **yakka**, **guruh**, **ota_ona**, **sinf**, **kasbiy**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AMSLT`

## Ishga tushirish

```bash
python maslahat/start.py
```

Brauzer: **http://localhost:10200**

## Testlar

```bash
python -m pytest maslahat/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali yaqinlashayotgan uchrashuv xabari
- PostgreSQL / doimiy saqlash
- Maxfiylik: ota-ona uchun qisqartirilgan ko‘rinish
