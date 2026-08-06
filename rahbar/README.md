# RAHBAR — Sinf rahbar daftari

Sinf rahbari o‘quvchi bilan suhbat, ota-ona aloqasi, uy tashrifi, tarbiya va yordam yozuvlarini yuritadi.

YIGILISH dan farqi: ota-ona yig‘ilishi emas — individual ish daftari. XULQ dan farqi: faqat intizom emas — suhbat, uy tashrifi va yordam. JURNAL dan farqi: baho emas — tarbiyaviy yozuvlar.

## Ishga tushirish

```bash
python rahbar/start.py
```

Web: http://localhost:20300  
Demo daftar kodi: **7ARHBR**

## Testlar

```bash
python -m pytest rahbar/server/tests -q
```

## Imkoniyatlar

- Mas’ul (sinf rahbari) ro‘yxatdan o‘tishi va daftar yaratishi
- Ochiq kod orqali yozuv loyihasi yuborish (`POST /api/public/panel/{code}/entries`)
- Mas’ul holatni yangilashi, ustuvorlik va chora qo‘shishi, o‘chirishi
- Ochiq `GET /api/public/panel/{code}` — ochiq yozuvlar (aloqa yashirin)
- Yozuv turlari: suhbat, ota-ona, uy tashrifi, tarbiya, yordam, tadbir, boshqa
- Holat: yangi → jarayonda → bajarildi → kuzatuvda → yopilgan / arxiv
- Metrikalar: jami, yangi, jarayon, bajarildi, kuzatuv, yuqori ustuvorlik
