export type BloodType = 'O-' | 'O+' | 'A-' | 'A+' | 'B-' | 'B+' | 'AB-' | 'AB+';

export type UserRole = 'donor' | 'patient' | 'hospital';

export type PlanId = 'free' | 'boost' | 'hospital_pro' | 'donor_plus';

export type RequestStatus = 'open' | 'matched' | 'fulfilled' | 'closed';

export interface User {
  id: string;
  phone: string;
  name: string;
  role: UserRole;
  bloodType?: BloodType;
  city: string;
  lat: number;
  lng: number;
  available: boolean;
  plan: PlanId;
  verified: boolean;
  createdAt: string;
}

export interface BloodRequest {
  id: string;
  requesterId: string;
  requesterName: string;
  role: UserRole;
  bloodType: BloodType;
  units: number;
  hospitalName: string;
  city: string;
  lat: number;
  lng: number;
  urgency: 'normal' | 'urgent' | 'critical';
  status: RequestStatus;
  boosted: boolean;
  radiusKm: number;
  note: string;
  createdAt: string;
  matchedDonorIds: string[];
}

export interface MatchResult {
  donor: User;
  distanceKm: number;
  compatible: boolean;
}

export interface Plan {
  id: PlanId;
  name: string;
  priceUzs: number;
  period: 'bir martalik' | 'oylik' | 'bepul';
  audience: string;
  features: string[];
  highlight?: boolean;
}
