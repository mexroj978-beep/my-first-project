# MEDPUNKT — Maktab tibbiy punkti

Hamshira o‘quvchi murojaatlarini (isitma, jarohat, allergiya va boshqalar) qayd etadi; ota-ona yoki ma’muriyat punkt kodi orqali holatni ko‘radi.

## Ishga tushirish

```bash
python medpunkt/start.py
```

Web: http://localhost:16100  
Demo punkt kodi: **7AMEDP**

## Testlar

```bash
python -m pytest medpunkt/server/tests -q
```

## Imkoniyatlar

- Hamshira ro‘yxatdan o‘tishi va medpunkt yaratishi
- Murojaat qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — punkt ro‘yxati
- Turlar: bosh og‘riq, isitma, jarohat, allergiya, dori, tekshiruv, boshqa
- Holat: qabul qilindi → ko‘rilmoqda → davolanmoqda → ota xabardor → yopildi / bekor
