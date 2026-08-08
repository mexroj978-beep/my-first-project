# BLOG — Maktab blog paneli

Sinf va maktab blog yozuvlarini bitta panelda yuritish: maqola, yangilik, ocherk, intervyu, qoralama, tahrir va nashr.

GAZETA dan farqi: bosma matbuot emas — raqamli blog oqimi. JURNALISTIKA dan farqi: umumiy media emas — blog postlari. PODKAST / VIDEO / FOTO dan farqi: audio/video/surat emas — matnli yozuv. RADIO dan farqi: efir jadvali emas — nashr qadamları.

## Ishga tushirish

```bash
python blog/start.py
```

Web: http://localhost:25300  
Demo panel kodi: **7ABLOG**

## Testlar

```bash
python -m pytest blog/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, foydalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: maqola, yangilik, ocherk, intervyu, sharh, eslatma, boshqa
- Rol: muallif, muharrir, korrektor, fotograf, tashkilotchi, ota_ona, boshqa
- Format: qoralama, tahrir, tekshiruv, nashr, seriya, yangilanish, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
