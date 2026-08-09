# STARTAP — Maktab o‘quvchi startaplari

G‘oyadan taqdimgacha: MVP, mentorlik, hakaton va inkubatsiya — bitta panelda.

TADBIRKORLIK dan farqi: umumiy tadbirkorlik darsi emas — startap pipeline. LOYIHA dan farqi: fan loyihasi emas — mahsulot/bozor g‘oyasi. HAKATON dan farqi: bir kunlik tadbir emas — davomiy inkubatsiya. KASB dan farqi: kasb yo‘nalishi emas — jamoa startapi.

## Ishga tushirish

```bash
python startap/start.py
```

Web: http://localhost:26400  
Demo panel kodi: **7ASTA**

## Testlar

```bash
python -m pytest startap/server/tests -q
```

## Imkoniyatlar

- Mentor/rahbar ro‘yxatdan o‘tishi va panel yaratishi
- Ochiq kod orqali startap yozuvini yuborish
- Holat, muhimlik (1–5) va izohni yangilash
- Ochiq `GET /api/public/panel/{code}` — arxiv va aloqa yashirin
- Tur: goya, mvp, prototip, pitch, tadqiqot, hamkorlik, boshqa
- Rol: asoschi, dasturchi, dizayner, marketolog, mentor, moliya, rahbar
- Usul: jamoa, mentorlik, hakaton, demo_kun, inkubatsiya, grant, boshqa
- Holat: kutilmoqda → tanlovda → inkubatsiyada / qayta / taqdim / arxiv
