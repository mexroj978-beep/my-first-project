# KUNDALIK — Maktab elektron kundaligi

O‘qituvchi kundalik qaydlarini yozadi, ota-ona **idora kodi** orqali sana, fan izohi va holatni ko‘radi.

Maktab Xabarnoma oilasiga mos oddiy elektron kundalik (baho jurnali emas — dars qaydi, vazifa eslatmasi, maqtov va ota-ona izohlari).

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Qayd qo‘shish / o‘chirish
- Holatni almashtirish: **yangi** ↔ **yuborildi** ↔ **oqildi** ↔ **muhim** ↔ **arxiv**
- Turi: **dars**, **vazifa**, **izoh**, **maqtov**, **eslatma**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7AKNDL`

## Ishga tushirish

```bash
python kundalik/start.py
```

Brauzer: **http://localhost:10700**

## Testlar

```bash
python -m pytest kundalik/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali yangi qayd xabari
- PostgreSQL / doimiy saqlash
- Ota-ona javob yozishi
