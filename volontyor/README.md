# VOLONTYOR — Maktab volontyor klubi

Mas’ul **tozalash, yordam, tadbir, mentorlik va donorlik** aksiyalarini yuritadi; idora kodi orqali jadval va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy volontyor dasturi: sana, tur va ish holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Aksiya qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tayyorlov** ↔ **elon** ↔ **ish** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **tozalash**, **yordam**, **tadbir**, **mentorlik**, **donorlik**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha volontyor aksiyalari
- Demo idora: `7AVOLN`

## Ishga tushirish

```bash
python volontyor/start.py
```

Brauzer: **http://localhost:15300**

## Testlar

```bash
python -m pytest volontyor/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali volontyor e’lonlari
- Soat hisobi va sertifikat
- PostgreSQL / doimiy saqlash
