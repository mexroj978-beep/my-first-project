# SPUTNIK — Maktab sun'iy yo'ldosh kuzatuvi jurnali

ISS o‘tishi, radio signal, orbit hisobi, TLE va pass bashorati — bitta panelda.

OBSERVATORIYA dan farqi: gumbaz / mehmon sessiyasi emas — sun'iy yo‘ldosh passlari, radio aloqa va orbit kuzatuvi.

## Ishga tushirish

```bash
python sputnik/start.py
```

Web: http://localhost:33700  
Demo panel kodi: **7ASPU**

## Testlar

```bash
python -m pytest sputnik/server/tests -q
```

## Imkoniyatlar

- Operator/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali kuzatuv yozuvini yuborish
- Holat, sifat bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: iss, radio, orbit, foto, signal, pass, tle, boshqa
- Rol: kuzatuvchi, radiochi, astronom, fizik, matematik, mentor, sinfdosh
- Usul: bashorat, kuzatuv, radio_aloqa, foto, jurnal, solishtirish, hisobot, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
