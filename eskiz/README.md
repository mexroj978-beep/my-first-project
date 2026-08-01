# ESKIZ — Dars jadvali

O‘qituvchi haftalik dars jadvalini tuzadi; ota-ona / o‘quvchi **sinf kodi** orqali kunlar va soatlar bo‘yicha jadvalni ko‘radi.

Maktab Xabarnoma (davomat), VAZIFA (uy vazifasi) va BAHO (baholar) yoniga mos oddiy vosita — endi dars jadvali ham ochiq.

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi (demo token)
- Sinf yaratish (ulashiladigan kod)
- Kun, soat (1–7), fan va xona bilan dars qo‘shish
- Band soatni qayta band qilishni bloklash
- Ota-ona sahifasi: sinf kodi bo‘yicha haftalik jadval
- Demo sinf: `7AESKZ`

## Ishga tushirish

```bash
python eskiz/start.py
```

Brauzer: **http://localhost:8400**

## Testlar

```bash
python -m pytest eskiz/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali jadval o‘zgarishi xabari
2. PostgreSQL saqlash
3. O‘qituvchi ismi / almashtirish qaydi
4. Maktab Xabarnoma sinf bilan bog‘lash
