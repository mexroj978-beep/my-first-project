# ATTESTATSIYA — Yillik attestatsiya

Sinf rahbari va o‘qituvchilar o‘quv yili yakunida baho, o‘tish va attestat yozuvlarini yuritadi; kod orqali ochiq ko‘rinadi.

## Ishga tushirish

```bash
python attestatsiya/start.py
```

Web: http://localhost:17400  
Demo attestat kodi: **7AATST**

## Testlar

```bash
python -m pytest attestatsiya/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi / sinf rahbari ro‘yxatdan o‘tishi va attestat daftarini yaratishi
- Yozuv qo‘shish / holatni yangilash / o‘chirish
- Ochiq `GET /api/public/office/{code}` — attestatsiya yozuvlari
- Turlari: baho, o'tish, qayta, sertifikat, tavsiya, boshqa
- Holat: qoralama → tayyor → tasdiq → berildi / bekor
