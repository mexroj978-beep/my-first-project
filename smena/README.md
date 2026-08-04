# SMENA — Maktab smena jadvali

Ma’muriyat sinflar uchun 1-/2-/3-smena, qisqa kun va onlayn rejimlarni e’lon qiladi; ota-ona maktab kodi orqali bugungi smenani ko‘radi.

## Ishga tushirish

```bash
python smena/start.py
```

Web: http://localhost:16200  
Demo smena kodi: **7ASMNA**

## Testlar

```bash
python -m pytest smena/server/tests -q
```

## Imkoniyatlar

- Ma’mur ro‘yxatdan o‘tishi va smena markazi yaratishi
- Smena yozuvi qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — smena ro‘yxati
- Turlar: 1-smena, 2-smena, 3-smena, qisqa kun, onlayn, maxsus
- Holat: rejalashtirilgan → e’lon qilindi → faol → kechiktirildi → yakunlandi / bekor
