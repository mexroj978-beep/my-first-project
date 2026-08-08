# FOTO — Maktab fotografiya paneli

Sinf va maktab foto ishlarini bitta panelda yuritish: reportaj, portret, tadbir suratları, tahrir va ko‘rgazma.

ALBOM dan farqi: foto albom katalogi emas — surat sessiyasi va tahrir oqimi. KINO dan farqi: video emas — kadr va uslub. GAZETA dan farqi: matbuot emas — fotografiya yozuvlari. FESTIVAL / MADANIYAT dan farqi: sahna dasturi emas — foto topshiriqlar. SANAT dan farqi: umumiy san’at emas — foto paneli.

## Ishga tushirish

```bash
python foto/start.py
```

Web: http://localhost:25000  
Demo panel kodi: **7AFOTO**

## Testlar

```bash
python -m pytest foto/server/tests -q
```

## Imkoniyatlar

- Tashkilotchi/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali yozuv yuborish (`POST /api/public/panel/{code}/entries`)
- Holat, foydalilik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: reportaj, portret, manzara, tadbir, ilmiy, studio, boshqa
- Rol: fotograf, muharrir, kurator, hakam, tashkilotchi, ota_ona, boshqa
- Format: surat_sessiya, tahrir, korgazma, konkurs, album, jonli, boshqa
- Holat: kutilmoqda → jarayonda → tekshiruvda / qayta / qabul / arxiv
