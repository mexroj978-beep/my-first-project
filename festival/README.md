# FESTIVAL — Maktab festivali paneli

Sinf va maktab festivallarini bitta panelda yuritish: konsertlar, spektakllar, ko‘rgazmalar, usta-darslar va stendlar.

TADBIR dan farqi: umumiy tadbir emas — festival dasturi va stendlar. TEATR / MUSIQA / RAQS dan farqi: alohida san’at katalogi emas — festival jadvali. HAKATON / KONFERENTSIYA dan farqi: kod yoki ma’ruza emas — sahna va pavilion oqimi. MUSOBAQA dan farqi: musobaqa ballari emas — festival dasturi. MADANIYAT dan farqi: umumiy madaniyat emas — festival yozuvlari.

## Ishga tushirish

```bash
python festival/start.py
```

Web: http://localhost:24900  
Demo panel kodi: **7AFEST**

## Testlar

```bash
python -m pytest festival/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, foydalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: konsert, spektakl, korgazma, usta_dars, yarmarka, sport_shou, boshqa
- Rol: ijrochi, boshlovchi, kongilli, hakam, tashkilotchi, ota_ona, boshqa
- Format: ochiq_sahna, pavilon, master_klass, parad, kechki, kunduzgi, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
