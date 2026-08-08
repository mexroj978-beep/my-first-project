# EKRAN — Maktab axborot ekrani paneli

Maktab foje, koridor va vestibul ekranlaridagi kontentni bitta panelda yuritish: yangilik, e’lon, jadval, sport, fan, bayram — matn, slayd, video-klip, tikker va joylash bosqichlari.

BYULLETEN / BLOG dan farqi: chop etiladigan son yoki blog oqimi emas — ekranga chiqadigan kontent. ELON dan farqi: umumiy e’lon doskasi emas — LED/axborot ekrani slotlari. VIDEO dan farqi: media kutubxona emas — ekran joylashuvi va chiqish tartibi.

## Ishga tushirish

```bash
python ekran/start.py
```

Web: http://localhost:25600  
Demo panel kodi: **7AEKR**

## Testlar

```bash
python -m pytest ekran/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali ekran materiali yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, foydalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: yangilik, elon, jadval, sport, fan, bayram, boshqa
- Rol: muharrir, dizayner, texnik, moderator, tashkilotchi, ota_ona, boshqa
- Format: reja, matn, slayd, video_klip, tikker, joylash, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
