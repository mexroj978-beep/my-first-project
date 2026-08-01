import { canDonate } from '../data/blood';
import { BloodRequest, MatchResult, User } from '../types';
import { distanceKm } from './geo';

export function findMatchingDonors(
  request: BloodRequest,
  donors: User[],
): MatchResult[] {
  return donors
    .filter((d) => d.role === 'donor' && d.available && d.bloodType)
    .map((donor) => {
      const distance = distanceKm(request.lat, request.lng, donor.lat, donor.lng);
      const compatible = canDonate(donor.bloodType!, request.bloodType);
      return { donor, distanceKm: distance, compatible };
    })
    .filter((m) => m.compatible && m.distanceKm <= request.radiusKm)
    .sort((a, b) => {
      // Donor Plus avval, keyin masofa
      const aBoost = a.donor.plan === 'donor_plus' ? 0 : 1;
      const bBoost = b.donor.plan === 'donor_plus' ? 0 : 1;
      if (aBoost !== bBoost) return aBoost - bBoost;
      return a.distanceKm - b.distanceKm;
    });
}
