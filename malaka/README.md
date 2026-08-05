# MALAKA — O‘qituvchi malaka oshiruvi

Kurs, seminar va sertifikat dasturlarini yuritadi; jurnal kodi orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python malaka/start.py
```

Web: http://localhost:18200  
Demo jurnal kodi: **7AMLKA**

## Testlar

```bash
python -m pytest malaka/server/tests -q
```

## Imkoniyatlar

- Koordinator ro‘yxatdan o‘tishi va malaka jurnali yaratishi
- Dastur bandi qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/board/{code}` — malaka dasturlari
- Turlar: kurs, seminar, vebinar, sertifikat, amaliyot, mentorlik, boshqa
- Daraja: maktab, tuman, viloyat, respublika, xalqaro
- Holat: loyiha → tasdiq → ijro → yakun / kechikkan / bekor
