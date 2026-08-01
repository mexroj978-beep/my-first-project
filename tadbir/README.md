# TADBIR — Maktab tadbirlari

Tashkilotchi bayram, yig‘ilish, sport va boshqa tadbirlarni taqvimga qo‘shadi; ota-ona / o‘quvchi **taqvim kodi** orqali sana, joy va turni ko‘radi.

Maktab Xabarnoma, VAZIFA, BAHO, ESKIZ, YOQLAMA, XABAR, OVQAT, KITOB va IMTIHON yoniga mos oddiy tadbirlar taqvimi.

## Imkoniyatlar

- Tashkilotchi ro‘yxatdan o‘tishi (demo token)
- Tadbirlar taqvimi yaratish (ulashiladigan kod)
- Tadbir qo‘shish / o‘chirish
- Holatni almashtirish: **rejalashtirilgan** ↔ **yakunlangan**
- Turlar: **bayram**, **yig‘ilish**, **sport**, **konsert**, **ekskursiya**
- Ota-ona sahifasi: taqvim kodi bo‘yicha ro‘yxat
- Demo taqvim: `7ATDBR`

## Ishga tushirish

```bash
python tadbir/start.py
```

Brauzer: **http://localhost:9000**

## Testlar

```bash
python -m pytest tadbir/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali eslatma (ertaga tadbir)
2. PostgreSQL saqlash
3. RSVP / ishtirok belgilash
4. Sana oralig‘i bo‘yicha filtr
