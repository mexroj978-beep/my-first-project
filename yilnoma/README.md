# YILNOMA — Maktab yilnomasi

O‘quv yili xotiralari, suratlar, yutuqlar, iqtiboslar va sinf sahifalarini bitta tahririyat panelida yig‘ish: yozish → tahrir → chop.

GALEREYA dan farqi: asar ekspozitsiyasi emas — yillik kitob (yearbook). ALBOM/FOTO dan farqi: oddiy surat to‘plami emas — tahririyat jarayoni. GAZETA/BYULLETEN dan farqi: tezkor nashr emas — yil yakuni kitobi. STEND/LAVHA dan farqi: foje e’lon yoki faxriy lavha emas.

## Ishga tushirish

```bash
python yilnoma/start.py
```

Web: http://localhost:26100  
Demo panel kodi: **7AYIL**

## Testlar

```bash
python -m pytest yilnoma/server/tests -q
```

## Imkoniyatlar

- Muharrir/tahririyat ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali sahifa materialini yuborish
- Holat, muhimlik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: xotira, surat, yutuq, iqtibos, tadbir, sinf_sahifa, boshqa
- Rol: muharrir, fotosuratchi, oquvchi, oqituvchi, sinf_rahbar, ota_ona, tahririyat
- Format: matn, foto_sahifa, kollaj, intervyu, xronologiya, grafik, boshqa
- Holat: kutilmoqda → yozilmoqda → tahrirda / qayta / chop / arxiv
