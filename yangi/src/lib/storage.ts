import AsyncStorage from '@react-native-async-storage/async-storage';
import { BloodRequest, User } from '../types';
import { DEMO_DONORS, DEMO_REQUESTS } from '../data/mock';

const KEYS = {
  user: '@yagi/user',
  requests: '@yagi/requests',
  donors: '@yagi/donors',
  onboarding: '@yagi/onboarding',
};

export async function loadUser(): Promise<User | null> {
  const raw = await AsyncStorage.getItem(KEYS.user);
  return raw ? (JSON.parse(raw) as User) : null;
}

export async function saveUser(user: User | null): Promise<void> {
  if (!user) {
    await AsyncStorage.removeItem(KEYS.user);
    return;
  }
  await AsyncStorage.setItem(KEYS.user, JSON.stringify(user));
}

export async function loadRequests(): Promise<BloodRequest[]> {
  const raw = await AsyncStorage.getItem(KEYS.requests);
  if (!raw) {
    await AsyncStorage.setItem(KEYS.requests, JSON.stringify(DEMO_REQUESTS));
    return DEMO_REQUESTS;
  }
  return JSON.parse(raw) as BloodRequest[];
}

export async function saveRequests(requests: BloodRequest[]): Promise<void> {
  await AsyncStorage.setItem(KEYS.requests, JSON.stringify(requests));
}

export async function loadDonors(): Promise<User[]> {
  const raw = await AsyncStorage.getItem(KEYS.donors);
  if (!raw) {
    await AsyncStorage.setItem(KEYS.donors, JSON.stringify(DEMO_DONORS));
    return DEMO_DONORS;
  }
  return JSON.parse(raw) as User[];
}

export async function saveDonors(donors: User[]): Promise<void> {
  await AsyncStorage.setItem(KEYS.donors, JSON.stringify(donors));
}
