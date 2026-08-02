# QONGIROQ — Maktab qo‘ng‘iroq jadvali

Dars boshlanishi, tanaffus va uyga chiqish qo‘ng‘iroqlarini yuritish: mas’ul jadvalni belgilaydi, ota-ona **idora kodi** orqali kunlik qo‘ng‘iroqlarni ko‘radi.

Maktab Xabarnoma va ESKIZ (dars jadvali) yoniga mos oddiy qo‘ng‘iroq jurnali.

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi (demo token)
- Idora yaratish (ulashiladigan kod)
- Qo‘ng‘iroq qo‘shish / o‘chirish
- Holatni almashtirish: **faol** ↔ **vaqtincha** ↔ **bekor**
- Turi: **dars_boshlandi**, **tanaffus**, **dars_tugadi**, **tushlik**, **uyga**, **maxsus**
- Kun: **dushanba** … **shanba**, yoki **har_kun**
- Ochiq sahifa: idora kodi bo‘yicha jadval
- Demo idora: `7AQNGR`

## Ishga tushirish

```bash
python qongiroq/start.py
```

Brauzer: **http://localhost:10000**

## Testlar

```bash
python -m pytest qongiroq/server/tests -q
```

## Tuzilishi

| Fayl / papka | Vazifa |
|--------------|--------|
| `server/main.py` | FastAPI API |
| `server/store.py` | In-memory ma’lumotlar |
| `server/static/` | Web UI |
| `start.py` | Serverni ishga tushirish |

## Keyingi qadamlar

- Telegram orqali bugungi o‘zgarish xabari
- PostgreSQL / doimiy saqlash
- Smena bo‘yicha alohida jadvallar
