# YOQLAMA — Maktab davomati

O‘qituvchi kunlik yo‘qlamani belgilaydi; ota-ona / o‘quvchi **sinf kodi** orqali kelgan–kelmaganlikni ko‘radi.

Maktab Xabarnoma (turniket), VAZIFA, BAHO va ESKIZ yoniga mos oddiy vosita — endi dars davomati ham ochiq.

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi (demo token)
- Sinf yaratish (ulashiladigan kod)
- O‘quvchi qo‘shish / o‘chirish
- Kunlik yo‘qlama: **keldi**, **kelmadi**, **kechikdi**
- Ota-ona sahifasi: sinf kodi bo‘yicha kunlar va statistika
- Demo sinf: `7AYQMA`

## Ishga tushirish

```bash
python yoqlama/start.py
```

Brauzer: **http://localhost:8500**

## Testlar

```bash
python -m pytest yoqlama/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali “kelmadi” xabari
2. PostgreSQL saqlash
3. Turniket (Maktab Xabarnoma) bilan solishtirish
4. Chorak bo‘yicha hisobot
