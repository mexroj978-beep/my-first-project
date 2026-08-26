# YULDUZ — Maktab yulduz / yulduzlar jurnali

Burj, yorqin yulduz, juft yulduz, meteor, qutb yulduzi, klaster va samoviy xaritalar — bitta panelda.

OY dan farqi: oy fazasi/krater emas — yulduzlar, burjlar, meteorlar va osmon xaritasi.

## Ishga tushirish

```bash
python yulduz/start.py
```

Web: http://localhost:32400  
Demo panel kodi: **7AYUL**

## Testlar

```bash
python -m pytest yulduz/server/tests -q
```

## Imkoniyatlar

- Kuzatuvchi/mentor ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yulduz kuzatuvi yuborish
- Holat, aniqliq bahosi (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: burj, yorqin, juft, meteora, qutb, klaster, xarita, boshqa
- Rol: kuzatuvchi, astronom, fizik, geograf, matematik, mentor, sinfdosh
- Usul: kuzatuv, olchov, foto, eskiz, solishtirish, yozuv, diagramma, boshqa
- Holat: kutilmoqda → tekshiruvda → tasdiqlandi / qayta / bajarildi / arxiv
