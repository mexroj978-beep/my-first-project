import { Plan } from '../types';

export const PLANS: Plan[] = [
  {
    id: 'free',
    name: 'Asosiy',
    priceUzs: 0,
    period: 'bepul',
    audience: 'Donor va bemor',
    features: [
      'SMS orqali ro‘yxatdan o‘tish',
      '1 ta shoshilinch so‘rov / kun',
      '15 km radiusda qidiruv',
      'Mos donorlarga push xabar',
    ],
  },
  {
    id: 'boost',
    name: 'Tezlashtirish',
    priceUzs: 45000,
    period: 'bir martalik',
    audience: 'Shoshilinch so‘rov',
    features: [
      'Radius 50 km gacha',
      '2× ko‘proq donorlarga SMS',
      'Prioritet navbat',
      '30 daqiqa ichida qayta yuborish',
    ],
    highlight: true,
  },
  {
    id: 'hospital_pro',
    name: 'Shifoxona Pro',
    priceUzs: 890000,
    period: 'oylik',
    audience: 'Klinika va shifoxona',
    features: [
      'Cheksiz qon so‘rovlari',
      'Tasdiqlangan shifoxona belgisi',
      'Analitika paneli',
      'Ko‘p filial / joylashuv',
      'Maxsus dispetcher yordami',
    ],
  },
  {
    id: 'donor_plus',
    name: 'Donor Plus',
    priceUzs: 29000,
    period: 'oylik',
    audience: 'Faol donorlar',
    features: [
      'Yuqori ko‘rinish',
      'Donatsiya tarixi',
      'Yaqin so‘rovlar haqida erta xabar',
      'Rahmat nishonlari',
    ],
  },
];

export function formatPrice(uzs: number): string {
  if (uzs === 0) return 'Bepul';
  return `${uzs.toLocaleString('uz-UZ')} so‘m`;
}
