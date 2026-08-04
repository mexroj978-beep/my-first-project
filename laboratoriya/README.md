# LABORATORIYA — Maktab laboratoriyasi tajriba jadvali

Laborant **kimyo, fizika, biologiya, informatika va ekologiya** tajribalarini yuritadi; laboratoriya kodi orqali jadvalni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy laboratoriya dasturi: sana, fan va mashg‘ulot holati.

## Imkoniyatlar

- Laborant ro‘yxatdan o‘tishi (demo token)
- Laboratoriya yaratish (ulashiladigan kod)
- Tajriba yozuvi qo‘shish / o‘chirish
- Holatni almashtirish: **rejalangan** ↔ **tayyor** ↔ **olib borilmoqda** ↔ **yakunlangan** ↔ **bekor** ↔ **kechikkan** ↔ **ta’mir**
- Fan: **kimyo**, **fizika**, **biologiya**, **informatika**, **ekologiya**, **boshqa**
- Ochiq sahifa: laboratoriya kodi bo‘yicha jadval
- Demo laboratoriya: `7ALABR`

## Ishga tushirish

```bash
python laboratoriya/start.py
```

Brauzer: **http://localhost:15600**

## Testlar

```bash
python -m pytest laboratoriya/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali tajriba eslatmalari
- Asboblar inventarizatsiyasi
- PostgreSQL / doimiy saqlash
