# INVENTAR — Maktab jihozlari hisobi

Maktab **omborchi / inventar mas’uli** texnika, mebel, sport va laboratoriya jihozlarini yuritadi; ombor kodi orqali ro‘yxatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy inventar paneli: sana, jihoz turi va holat.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Ombor yaratish (ulashiladigan kod)
- Jihoz yozuvi qo‘shish / o‘chirish
- Holatni almashtirish: **omborda** ↔ **foydalanishda** ↔ **bron** ↔ **ta’mirda** ↔ **yo‘qolgan** ↔ **hisobdan chiqarilgan** ↔ **qaytarildi**
- Tur: **texnika**, **mebel**, **sport**, **laboratoriya**, **o‘quv qurollari**, **boshqa**
- Ochiq sahifa: ombor kodi bo‘yicha ro‘yxat
- Demo ombor: `7AINVT`

## Ishga tushirish

```bash
python inventar/start.py
```

Brauzer: **http://localhost:15900**

## Testlar

```bash
python -m pytest inventar/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali ta’mir / yo‘qolgan ogohlantirishlari
- Inventar raqami va shtrix-kod
- PostgreSQL / doimiy saqlash
