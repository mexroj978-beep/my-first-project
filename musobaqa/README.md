# MUSOBAQA — Maktab musobaqalari

Fan olimpiadalari va sport/san’at tanlovlarini yuritish: mas’ul o‘qituvchi ishtirokchilarni qo‘shadi, ota-ona **markaz kodi** orqali kim qachon qaysi musobaqada ekanini ko‘radi.

Maktab Xabarnoma va boshqa mini-dasturlar yoniga mos oddiy musobaqalar jurnali.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Markaz yaratish (ulashiladigan kod)
- Musobaqa ishtirokini qo‘shish / o‘chirish
- Holatni almashtirish: **rejalashtirilgan** ↔ **tayyorlanmoqda** ↔ **ishtirok** ↔ **yakunlandi** ↔ **bekor**
- Fanlar: **matematika**, **fizika**, **informatika**, **ona_tili**, **ingliz**, **sport**, **sanat**, **boshqa**
- Daraja: **maktab**, **tuman**, **viloyat**, **respublika**, **xalqaro**
- Ochiq sahifa: markaz kodi bo‘yicha ishtiroklar
- Demo markaz: `7AMSBQ`

## Ishga tushirish

```bash
python musobaqa/start.py
```

Brauzer: **http://localhost:9900**

## Testlar

```bash
python -m pytest musobaqa/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali ota-onaga yaqinlashayotgan musobaqa xabari
- PostgreSQL / doimiy saqlash
- Natijalar reytingi va diplomlar
