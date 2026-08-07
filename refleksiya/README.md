# REFLEKSIYA — Dars refleksiya paneli

Darsdan keyin nima yaxshi bo‘ldi, nima yaxshilanadi va keyingi qadamni bitta panelda yuritish.

ISHLANMA dan farqi: dars ishlanmasi rejalashtirish emas — darsdan keyingi refleksiya. DAFTAR dan farqi: baho jurnali emas — tahlil va keyingi qadam. SUHBAT dan farqi: ota-ona uchrashuvi emas — o‘qituvchi/o‘quvchi refleksiyasi.

## Ishga tushirish

```bash
python refleksiya/start.py
```

Web: http://localhost:21300  
Demo panel kodi: **7AREFL**

## Testlar

```bash
python -m pytest refleksiya/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va refleksiya paneli yaratishi
- Ochiq kod orqali refleksiya yuborish (`POST /api/public/panel/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Refleksiya turi: dars oxiri, choraklik, o‘zini, o‘quvchi, guruh, metodika, boshqa
- Fokus: mavzu, ishtirok, intizom, baholash, resurs, muhit, boshqa
- Holat: loyiha → tekshiruvda → tasdiqlangan / amalga / yopiq / arxiv
