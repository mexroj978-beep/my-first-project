# XAYRIYA — Maktab xayriya kampaniyalari

Pul, kiyim, kitob, oziq-ovqat va jihoz yig‘imlarini bitta panelda kuzating: e’lon → yig‘ish → tekshiruv → topshirish.

VOLONTYOR dan farqi: umumiy ko‘ngilli ish emas — aniq yig‘im kampaniyasi. BUDJET/TO‘LOV dan farqi: maktab moliyasi emas — xayriya yordami. YORDAM dan farqi: individual so‘rov emas — jamoaviy aksiya. OMBOR dan farqi: inventar ombori emas — yig‘ilgan yordamni yetkazish.

## Ishga tushirish

```bash
python xayriya/start.py
```

Web: http://localhost:26200  
Demo panel kodi: **7AXAY**

## Testlar

```bash
python -m pytest xayriya/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yig‘im yozuvini yuborish
- Holat, muhimlik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: pul, kiyim, kitob, oziq, jihoz, xizmat, boshqa
- Rol: tashkilotchi, volontyor, oquvchi, oqituvchi, ota_ona, homiy, rahbar
- Usul: yigim, yarmarka, aksiya, onlayn, eshikma_eshik, tadbir, boshqa
- Holat: kutilmoqda → yigilmoqda → tekshiruvda / qayta / topshirildi / arxiv
