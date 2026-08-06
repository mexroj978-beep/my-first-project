# UYVAZIFA — Uy vazifalari daftari

O‘qituvchi uy vazifalarini beradi, muddat va holatni kuzatadi; daftar kodi orqali ochiq ko‘rinadi.

VAZIFA dan farqi: fan bo‘yicha tasnif, topshirish/tekshirish oqimi va kechikish holati.

## Ishga tushirish

```bash
python uyvazifa/start.py
```

Web: http://localhost:18800  
Demo daftar kodi: **7AUYVZ**

## Testlar

```bash
python -m pytest uyvazifa/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va daftar yaratishi
- Uy vazifa qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/board/{code}` — vazifalar ro‘yxati
- Turlar: yozma, og‘zaki, test, loyiha, ijodiy, amaliy, boshqa
- Fan: matematika, ona tili, adabiyot, ingliz, fizika, informatika, boshqa
- Holat: berildi → bajarilmoqda → topshirildi → tekshiruvda → baholandi / kechikdi / arxiv
