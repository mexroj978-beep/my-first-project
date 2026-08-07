# DAFTAR — Elektron sinf daftari

Sinf bo‘yicha dars mavzusi, baho turi va o‘quvchi baholarini bitta daftar panelida yuritish.

JURNAL dan farqi: faqat dars qaydlari emas — fan + baho turi + baho. BAHO dan farqi: ota-ona kabineti emas — o‘qituvchi sinf daftari. DAVOMAT dan farqi: davomat emas — baholash yozuvlari.

## Ishga tushirish

```bash
python daftar/start.py
```

Web: http://localhost:21100  
Demo daftar kodi: **7ADAFT**

## Testlar

```bash
python -m pytest daftar/server/tests -q
```

## Imkoniyatlar

- O‘qituvchi ro‘yxatdan o‘tishi va sinf daftari yaratishi
- Ochiq kod orqali baho yozuvi (`POST /api/public/daftar/{code}/entries`)
- O‘qituvchi holat, baho (1–5) va izohni yangilashi
- Ochiq `GET /api/public/daftar/{code}` — arxiv va aloqa yashirin
- Fanlar: matematika, ona tili, ingliz, fizika, kimyo, biologiya, tarix, informatika, boshqa
- Baho turi: joriy, og‘zaki, yozma, nazorat, uy vazifa, chorak, yillik
- Holat: yozildi → tekshirildi → tasdiqlandi / tuzatildi / yopiq / arxiv
