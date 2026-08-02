# RUXSAT — Maktab ruxsatnomalari

Xodim (sinf rahbari / navbatchi) erta chiqish va darsdan ozod ruxsatnomalarini joylaydi; ota-ona **idora kodi** orqali holatni ko‘radi.

Maktab Xabarnoma, VAZIFA, BAHO, ESKIZ, YOQLAMA, XABAR, OVQAT, KITOB, IMTIHON, TADBIR, AVTOBUS, KLUB, UCHRASHUV va TOPILMA yoniga mos oddiy ruxsatnoma ro‘yxati.

## Imkoniyatlar

- Xodim ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Ruxsatnoma qo‘shish / o‘chirish
- Holatni almashtirish: **kutilmoqda** ↔ **tasdiqlangan** ↔ **rad_etilgan** ↔ **bajarildi**
- Sabablar: **erta_chiqish**, **tibbiy**, **oilaviy**, **musobaqa**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ruxsatnomalar
- Demo idora: `7ARXST`

## Ishga tushirish

```bash
python ruxsat/start.py
```

Brauzer: **http://localhost:9500**

## Testlar

```bash
python -m pytest ruxsat/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali yangi ruxsatnoma xabari
2. PostgreSQL saqlash
3. Ota-ona onlayn so‘rov yuborishi
4. QR kod bilan darvozada tekshirish
