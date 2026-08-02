# AVTOBUS — Maktab avtobuslari

Dispetcher marshrut, bekat va vaqtlarni joylaydi; ota-ona / o‘quvchi **marshrut kodi** orqali qachon va qayerda avtobus to‘xtashini ko‘radi.

Maktab Xabarnoma, VAZIFA, BAHO, ESKIZ, YOQLAMA, XABAR, OVQAT, KITOB, IMTIHON va TADBIR yoniga mos oddiy avtobus jadvali.

## Imkoniyatlar

- Dispetcher ro‘yxatdan o‘tishi (demo token)
- Marshrut yaratish (ulashiladigan kod)
- Bekat qo‘shish / o‘chirish
- Holatni almashtirish: **faol** ↔ **to‘xtatilgan**
- Smena: **ertalab**, **kechki**, **maxsus**
- Yo‘nalish: **borish** (uy → maktab), **qaytish** (maktab → uy)
- Ota-ona sahifasi: marshrut kodi bo‘yicha bekatlar
- Demo marshrut: `7AAVTO`

## Ishga tushirish

```bash
python avtobus/start.py
```

Brauzer: **http://localhost:9100**

## Testlar

```bash
python -m pytest avtobus/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali kechikish xabari
2. PostgreSQL saqlash
3. Jonli GPS holati
4. Sevimli bekatni belgilash
