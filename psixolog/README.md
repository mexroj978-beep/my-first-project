# PSIXOLOG — Maktab psixolog kabineti

Maktab **psixologi** stress, oila, o‘qish, munosabat va xulq bo‘yicha maslahat uchrashuvlarini yuritadi; kabinet kodi orqali jadvalni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy psixolog kabineti: sana, mavzu turi va uchrashuv holati.

## Imkoniyatlar

- Psixolog ro‘yxatdan o‘tishi (demo token)
- Kabinet yaratish (ulashiladigan kod)
- Uchrashuv yozuvi qo‘shish / o‘chirish
- Holatni almashtirish: **rejalangan** ↔ **tasdiqlangan** ↔ **olib borilmoqda** ↔ **yakunlangan** ↔ **bekor** ↔ **kechikkan** ↔ **qayta reja**
- Mavzu: **stress**, **oila**, **o‘qish**, **munosabat**, **xulq**, **boshqa**
- Ochiq sahifa: kabinet kodi bo‘yicha jadval
- Demo kabinet: `7APSIX`

## Ishga tushirish

```bash
python psixolog/start.py
```

Brauzer: **http://localhost:15800**

## Testlar

```bash
python -m pytest psixolog/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali uchrashuv eslatmalari
- Maxfiylik darajasi (faqat psixolog ko‘radi)
- PostgreSQL / doimiy saqlash
