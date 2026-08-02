# MUKOFOT — Maktab mukofotlari

Maktab mukofotlari va faxriy yorliqlarni yuritish: mas’ul mukofot qo‘shadi, ota-ona **idora kodi** orqali tur, sana va holatni ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy mukofot jurnali (olimpiada emas — yorliq, medal, diplom va sertifikatlar).

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Mukofot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tasdiqlangan** ↔ **topshirildi** ↔ **qoldirildi** ↔ **bekor**
- Turi: **yorliq**, **medal**, **diplom**, **sertifikat**, **kubok**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AMKFT`

## Ishga tushirish

```bash
python mukofot/start.py
```

Brauzer: **http://localhost:10400**

## Testlar

```bash
python -m pytest mukofot/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali yaqinlashayotgan topshirish xabari
- PostgreSQL / doimiy saqlash
- Surat / skan fayl biriktirish
