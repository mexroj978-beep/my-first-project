# MULOQOT — Maktab aloqa paneli

Ota-ona, o‘qituvchi va o‘quvchi o‘rtasidagi telefon, uchrashuv, xat, messenger va yig‘ilish muloqotlarini bitta panelda yuritish.

XABAR dan farqi: umumiy bildirishnomalar emas — aniq suhbat yozuvlari. SUHBAT dan farqi: faqat jadval emas — mazmun, sifat va keyingi javob. HAMKORLIK dan farqi: tadbir/vaxta hissasi emas — aloqa kanali va muloqot sifati. OTAONA dan farqi: ommaviy xabar emas — tomonlararo dialog kuzatuvi.

## Ishga tushirish

```bash
python muloqot/start.py
```

Web: http://localhost:23700  
Demo panel kodi: **7AMULO**

## Testlar

```bash
python -m pytest muloqot/server/tests -q
```

## Imkoniyatlar

- Aloqa koordinatorining ro‘yxatdan o‘tishi va muloqot paneli yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, sifat (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: telefon, uchrashuv, xat, messenger, yigilish, eslatma, boshqa
- Tomon: otaona, oqituvchi, oquvchi, rahbar, psixolog, sinf, boshqa
- Ritm: bir_martalik, kunlik, haftalik, choraklik, shoshilinch, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
