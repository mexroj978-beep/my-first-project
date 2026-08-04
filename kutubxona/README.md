# KUTUBXONA — Maktab kutubxonasi katalogi

Kutubxonachi **darslik, badiiy, ilmiy, lug‘at va jurnal** fondini yuritadi; kutubxona kodi orqali kitob holatini ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy kutubxona dasturi: sana, tur va berish holati.

## Imkoniyatlar

- Kutubxonachi ro‘yxatdan o‘tishi (demo token)
- Kutubxona yaratish (ulashiladigan kod)
- Kitob / berish yozuvi qo‘shish / o‘chirish
- Holatni almashtirish: **mavjud** ↔ **bron** ↔ **berilgan** ↔ **kechikkan** ↔ **qaytarilgan** ↔ **ta’mir** ↔ **yo‘qolgan**
- Tur: **darslik**, **badiiy**, **ilmiy**, **lug‘at**, **jurnal**, **boshqa**
- Ochiq sahifa: kutubxona kodi bo‘yicha katalog
- Demo kutubxona: `7AKUTB`

## Ishga tushirish

```bash
python kutubxona/start.py
```

Brauzer: **http://localhost:15500**

## Testlar

```bash
python -m pytest kutubxona/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali muddat eslatmalari
- QR kod bilan kitob qidirish
- PostgreSQL / doimiy saqlash
