# MENTOR — Maktab mentorlik dasturi

Koordinator **matematika, til, fan, kasb va psixologiya** yo‘nalishidagi mentorlik sessiyalarini yuritadi; dastur kodi orqali jadvalni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy mentorlik dasturi: sana, yo‘nalish va sessiya holati.

## Imkoniyatlar

- Koordinator ro‘yxatdan o‘tishi (demo token)
- Mentorlik dasturi yaratish (ulashiladigan kod)
- Sessiya yozuvi qo‘shish / o‘chirish
- Holatni almashtirish: **rejalangan** ↔ **tasdiqlangan** ↔ **olib borilmoqda** ↔ **yakunlangan** ↔ **bekor** ↔ **kechikkan** ↔ **qayta reja**
- Yo‘nalish: **matematika**, **til**, **fan**, **kasb**, **psixologiya**, **boshqa**
- Ochiq sahifa: dastur kodi bo‘yicha jadval
- Demo dastur: `7AMENT`

## Ishga tushirish

```bash
python mentor/start.py
```

Brauzer: **http://localhost:15700**

## Testlar

```bash
python -m pytest mentor/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali sessiya eslatmalari
- Mentor–mentee juftlashavi
- PostgreSQL / doimiy saqlash
