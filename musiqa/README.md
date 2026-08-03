# MUSIQA — Maktab musiqasi

Mas’ul **xor, orkestr, solo, ansambl va konsert** mashqlarini yuritadi; idora kodi orqali afisha va holatni ochiq ko‘rish mumkin.

Maktab Xabarnoma oilasiga mos oddiy musiqa dasturi: sana, tur va ijro holati.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Tadbir qo‘shish / o‘chirish
- Holatni almashtirish: **reja** ↔ **mashq** ↔ **elon** ↔ **ijro** ↔ **yakun** ↔ **arxiv** ↔ **bekor**
- Tur: **xor**, **orkestr**, **solo**, **ansambl**, **konsert**, **boshqa**
- Ochiq sahifa: idora kodi bo‘yicha musiqa tadbirlari
- Demo idora: `7AMUSQ`

## Ishga tushirish

```bash
python musiqa/start.py
```

Brauzer: **http://localhost:13300**

## Testlar

```bash
python -m pytest musiqa/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali konsert e’lonlari
- Afisha PDF / ishtirokchilar ro‘yxati
- PostgreSQL / doimiy saqlash
