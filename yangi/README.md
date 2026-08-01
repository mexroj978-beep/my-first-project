# YAGI — Qon Donorlari va Bemorlarni Bog‘lovchi Ilova

O‘zbekiston uchun donorlar va qon qidirayotgan bemor/shifoxonalarni **qon guruhi + geolokatsiya** asosida bog‘lovchi mobil ilova.

## Asosiy imkoniyatlar

- SMS orqali kirish (demo OTP; keyin Eskiz/Playmobile)
- Donor / bemor / shifoxona rollari
- Mos donorlarni avtomatik topish va xabarnoma
- Pullik model: Tezlashtirish, Shifoxona Pro, Donor Plus

## Pullik model

| Tarif | Narx | Kim uchun |
|-------|------|-----------|
| Asosiy | Bepul | Donor va bemor (1 so‘rov/kun, 15 km) |
| Tezlashtirish | 45 000 so‘m | Shoshilinch so‘rov (50 km + ko‘proq SMS) |
| Shifoxona Pro | 890 000 so‘m/oy | Klinika (cheksiz so‘rov, analitika) |
| Donor Plus | 29 000 so‘m/oy | Faol donorlar (yuqori ko‘rinish) |

**Tamoyil:** hayotni saqlash uchun asosiy shoshilinch so‘rov bepul qoladi; daromad shifoxona obunasi va tezlashtirishdan.

## Ishga tushirish

```bash
cd F:\yagi
npm install
npx expo start
```

Keyin QR kodni Expo Go ilovasida oching yoki `w` (web) bosing.

## Keyingi qadamlar

1. Haqiqiy SMS gateway (Eskiz.uz)
2. Payme / Click to‘lov
3. Backend (API + PostgreSQL)
4. Push notification (Expo Notifications)
5. Haqiqiy GPS (expo-location)
