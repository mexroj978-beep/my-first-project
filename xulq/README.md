# XULQ — Maktab xulq-atvor qaydlari

Xodim (sinf rahbari / tarbiyachi) ijobiy va salbiy xulq qaydlarini joylaydi; ota-ona **idora kodi** orqali holatni ko‘radi.

Maktab Xabarnoma va boshqa mini-dasturlar yoniga mos oddiy xulq jurnalı.

## Imkoniyatlar

- Xodim ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Xulq qaydi qo‘shish / o‘chirish
- Holatni almashtirish: **yangi** ↔ **ota_xabardor** ↔ **korib_chiqildi** ↔ **yopildi**
- Turlari: **maqtov**, **yordam**, **faollik**, **ogohlantirish**, **intizom**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha qaydlar
- Demo idora: `7AXULQ`

## Ishga tushirish

```bash
python xulq/start.py
```

Brauzer: **http://localhost:9600**

## Testlar

```bash
python -m pytest xulq/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali ota-onaga yangi qayd xabari
- PostgreSQL / doimiy saqlash
- Ball tizimi (ijobiy/salbiy)
