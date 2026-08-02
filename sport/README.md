# SPORT — Maktab sport jamoalari

Maktab sport o‘yinlari va mashg‘ulotlarini yuritish: mas’ul uchrashuv qo‘shadi, ota-ona **idora kodi** orqali sport turi, sana va holatni ko‘radi.

Maktab Xabarnoma va MUSOBAQA yoniga mos oddiy sport jurnali (olimpiada emas — jamoa o‘yinlari va mashg‘ulotlar).

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- O‘yin / mashg‘ulot qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **tasdiqlangan** ↔ **oynaildi** ↔ **qoldirildi** ↔ **bekor**
- Turi: **futbol**, **basketbol**, **voleybol**, **yugurish**, **shaxmat**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha ro‘yxat
- Demo idora: `7ASPRT`

## Ishga tushirish

```bash
python sport/start.py
```

Brauzer: **http://localhost:10300**

## Testlar

```bash
python -m pytest sport/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali yaqinlashayotgan o‘yin xabari
- PostgreSQL / doimiy saqlash
- Natija (hisob) maydoni va jamoa tarkibi
