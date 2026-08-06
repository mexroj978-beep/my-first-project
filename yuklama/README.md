# YUKLAMA — O‘qituvchi dars yuklamasi

Direktor o‘rinbosari o‘qituvchilarning haftalik dars soatlari va stavkasini rejalashtiradi; ortiqcha yuklama ogohlantiriladi.

TABEL dan farqi: ish vaqti jadvali o‘rniga fan + sinf + haftalik soat + stavka me’yori. KPI dan farqi: foiz maqsad emas, soat yuklamasi.

## Ishga tushirish

```bash
python yuklama/start.py
```

Web: http://localhost:19500  
Demo panel kodi: **7AYKLM**

## Testlar

```bash
python -m pytest yuklama/server/tests -q
```

## Imkoniyatlar

- Mas’ul ro‘yxatdan o‘tishi va yuklama paneli yaratishi
- Ochiq kod orqali taklif yuborish (`POST /api/public/panel/{code}/loads`)
- Mas’ul holatni yangilashi, izoh yozishi, o‘chirishi
- Ochiq `GET /api/public/panel/{code}` — ochiq yuklamalar (telefon yashirin)
- Fanlar: matematika, ona tili, ingliz, tarix, fizika, kimyo, biologiya, informatika, jismoniy, boshqa
- Holat: reja → tasdiqlangan / qayta ko‘rib / arxiv
- Metrikalar: jami soat, ortiqcha yuklama, kam yuklama, o‘rtacha yuklama %
