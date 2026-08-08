# BYULLETEN — Maktab byulleteni paneli

Sinf va maktab byulleten materiallarini bitta panelda yuritish: yangilik, e’lon, sport, fan, tadbir, reja, yig‘ish, tahrir, dizayn, chop va tarqatish.

BLOG dan farqi: doimiy blog oqimi emas — sonli (haftalik/oylik) byulleten nashri. GAZETA dan farqi: bosma gazeta tahririyati emas — byulleten bo‘limlari va tarqatish bosqichlari. JURNALISTIKA dan farqi: umumiy media emas — byulleten soni. RADIO / PODKAST / VIDEO dan farqi: efir/audio/video emas — matnli byulleten.

## Ishga tushirish

```bash
python byulleten/start.py
```

Web: http://localhost:25400  
Demo panel kodi: **7ABYUL**

## Testlar

```bash
python -m pytest byulleten/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali material yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, foydalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: yangilik, elon, sport, fan, tadbir, otaona_bolim, boshqa
- Rol: muharrir, muallif, dizayner, tarqatuvchi, tashkilotchi, ota_ona, boshqa
- Format: reja, yigish, tahrir, dizayn, chop, tarqatish, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
