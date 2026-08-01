# OVQAT — Maktab oshxona menyusi

Oshxona mas'uli kunlik menyu joylaydi; ota-ona / o‘quvchi **oshxona kodi** orqali nonushta, tushlik va poldnikni ko‘radi.

Maktab Xabarnoma, VAZIFA, BAHO, ESKIZ, YOQLAMA va XABAR yoniga mos oddiy oshxona doskasi.

## Imkoniyatlar

- Oshxona mas'uli ro‘yxatdan o‘tishi (demo token)
- Oshxona yaratish (ulashiladigan kod)
- Kunlik menyu qo‘shish / o‘chirish
- Ovqat turlari: **nonushta**, **tushlik**, **poldnik**
- Bugungi kunni ajratib ko‘rsatish
- Ota-ona sahifasi: oshxona kodi bo‘yicha menyu
- Demo oshxona: `7AOVQT`

## Ishga tushirish

```bash
python ovqat/start.py
```

Brauzer: **http://localhost:8700**

## Testlar

```bash
python -m pytest ovqat/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali bugungi menyu xabari
2. PostgreSQL saqlash
3. Allergiya / vegetarian belgilari
4. Haftalik menyu shablonlari
