# TOPILMA — Maktab topilmalar byurosi

Xodim topilgan buyumlarni joylaydi; o‘quvchi yoki ota-ona **byuro kodi** orqali nima topilganini, qayerda va qachon ekanini ko‘radi.

Maktab Xabarnoma, VAZIFA, BAHO, ESKIZ, YOQLAMA, XABAR, OVQAT, KITOB, IMTIHON, TADBIR, AVTOBUS, KLUB va UCHRASHUV yoniga mos oddiy topilmalar ro‘yxati.

## Imkoniyatlar

- Xodim ro‘yxatdan o‘tishi (demo token)
- Byuro yaratish (ulashiladigan kod)
- Buyum qo‘shish / o‘chirish
- Holatni almashtirish: **saqlanmoqda** ↔ **egasiga_berildi** ↔ **yopiq**
- Turlar: **kiyim**, **sumka**, **elektronika**, **hujjat**, **kalit**, **boshqa**
- Ochiq sahifa: byuro kodi bo‘yicha buyumlar
- Demo byuro: `7ATOPL`

## Ishga tushirish

```bash
python topilma/start.py
```

Brauzer: **http://localhost:9400**

## Testlar

```bash
python -m pytest topilma/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali yangi topilma xabari
2. PostgreSQL saqlash
3. Rasm yuklash
4. Egasi so‘rovini onlayn qoldirish
