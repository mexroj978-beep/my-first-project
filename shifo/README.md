# SHIFO — Maktab tibbiy punkti

Hamshira yoki tibbiy xodim o‘quvchi murojaatlarini qayd etadi; ota-ona **idora kodi** orqali holatni ko‘radi.

Maktab Xabarnoma va boshqa mini-dasturlar yoniga mos oddiy tibbiy jurnal.

## Imkoniyatlar

- Xodim ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Tibbiy murojaat qo‘shish / o‘chirish
- Holatni almashtirish: **qabulda** ↔ **davolanmoqda** ↔ **ota_xabardor** ↔ **uyga_yuborildi** ↔ **yopildi**
- Sabablari: **isitma**, **boshi_ogriq**, **jarohat**, **allergiya**, **dori**, **boshqa**
- Daraja: **yengil**, **ortacha**, **shoshilinch**
- Ochiq sahifa: idora kodi bo‘yicha murojaatlar
- Demo idora: `7ASHFO`

## Ishga tushirish

```bash
python shifo/start.py
```

Brauzer: **http://localhost:9700**

## Testlar

```bash
python -m pytest shifo/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali ota-onaga yangi murojaat xabari
- PostgreSQL / doimiy saqlash
- Allergiya va surunkali kasalliklar kartasi
