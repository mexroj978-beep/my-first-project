# UCHRASHUV — Ota-ona uchrashuvlari

O‘qituvchi uchrashuv jadvalini joylaydi; ota-ona **jadval kodi** orqali sana, vaqt, xona va holatni ko‘radi.

Maktab Xabarnoma, VAZIFA, BAHO, ESKIZ, YOQLAMA, XABAR, OVQAT, KITOB, IMTIHON, TADBIR, AVTOBUS va KLUB yoniga mos oddiy uchrashuvlar jadvali.

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi (demo token)
- Jadval yaratish (ulashiladigan kod)
- Uchrashuv qo‘shish / o‘chirish
- Holatni almashtirish: **ochiq** ↔ **band** ↔ **bekor**
- Turlar: **umumiy**, **shaxsiy**, **fan**, **tarbiya**, **imtihon**
- Ota-ona sahifasi: jadval kodi bo‘yicha uchrashuvlar
- Demo jadval: `7AUCHR`

## Ishga tushirish

```bash
python uchrashuv/start.py
```

Brauzer: **http://localhost:9300**

## Testlar

```bash
python -m pytest uchrashuv/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali yangi uchrashuv xabari
2. PostgreSQL saqlash
3. Ota-ona onlayn band qilish
4. Kalendar eksport (ICS)
