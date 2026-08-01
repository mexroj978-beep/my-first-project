# BAHO — Elektron jurnal

O‘qituvchi baho qo‘yadi; ota-ona / o‘quvchi **shaxsiy kod** orqali o‘rtacha va fanlar bo‘yicha natijani ko‘radi.

Maktab Xabarnoma (davomat) va VAZIFA (uy vazifasi) yoniga mos oddiy vosita — endi baholar ham ochiq.

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi (demo token)
- Sinf yaratish + o‘quvchi qo‘shish (ulashiladigan kod)
- Fan, baho (2–5), izoh va sana bilan qayd
- Ota-ona sahifasi: o‘quvchi kodi bo‘yicha o‘rtacha + jurnali
- Demo o‘quvchi: `ALI7A`

## Ishga tushirish

```bash
python baho/start.py
```

Brauzer: **http://localhost:8300**

## Testlar

```bash
python -m pytest baho/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

1. Telegram orqali ota-onalarga yangi baho xabari
2. PostgreSQL saqlash
3. Chorak / yillik hisobot
4. Maktab Xabarnoma ota-ona akkaunti bilan bog‘lash
