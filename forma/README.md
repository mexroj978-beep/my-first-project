# FORMA — Maktab formasi buyurtmalari

Ota-ona yoki o‘quvchi forma buyurtma qiladi; mas’ul **idora kodi** orqali buyurtmalar, turi va holatni yuritadi.

Maktab Xabarnoma oilasiga mos oddiy forma buyurtma dasturi: sana, o‘lcham, turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Forma buyurtmasi qo‘shish / o‘chirish
- Holatni almashtirish: **kutilmoqda** ↔ **tayyorlanmoqda** ↔ **tayyor** ↔ **berildi** ↔ **bekor**
- Turi: **yozgi**, **qishki**, **sport**, **galstuk**, **nishon**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AFRMA`

## Ishga tushirish

```bash
python forma/start.py
```

Brauzer: **http://localhost:11800**

## Testlar

```bash
python -m pytest forma/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali buyurtma eslatmasi
- To‘lov / Click integratsiyasi
- PostgreSQL / doimiy saqlash
