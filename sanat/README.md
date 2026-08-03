# SANAT — Maktab tasviriy san’ati

Mas’ul **rasm, grafika, haykal, ko‘rgazma va dars** tadbirlarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy tasviriy san’at dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Tadbir qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **rasm**, **grafika**, **haykal**, **korga**, **dars**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha san’at tadbirlari
- Demo idora: `7ASANT`

## Ishga tushirish

```bash
python sanat/start.py
```

Brauzer: **http://localhost:13700**

## Testlar

```bash
python -m pytest sanat/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali ko‘rgazma e’lonlari
- Asarlar galereyasi / portfolio
- PostgreSQL / doimiy saqlash
