# LAVHA — Maktab faxriy lavhasi paneli

O‘qish, fan, sport, ijod, intizom va volontyorlik nominatsiyalarini bitta faxriy lavhada yuritish: oylik, chorak, yillik va maktab miqyosidagi e’tirof bosqichlari.

MUKOFOT dan farqi: sovrin berish emas — lavhaga chiqarish nominatsiyasi. REYTING dan farqi: ball jadvali emas — faxriy lavha yozuvlari. SERTIFIKAT / PORTFOLIO dan farqi: hujjat yoki papka emas — ochiq lavha paneli. OLIMPIADA / STIPENDIYA dan farqi: musobaqa yoki to‘lov emas — maktab ichidagi e’tirof.

## Ishga tushirish

```bash
python lavha/start.py
```

Web: http://localhost:25800  
Demo panel kodi: **7ALAV**

## Testlar

```bash
python -m pytest lavha/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali nominatsiya yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, namunalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: oqish, fan, sport, ijod, intizom, volontyor, boshqa
- Rol: nominant, tavsiya_etuvchi, komissiya, rahbar, tashkilotchi, ota_ona, boshqa
- Format: oylik, chorak, yillik, bir_martalik, sinflararo, maktab, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
