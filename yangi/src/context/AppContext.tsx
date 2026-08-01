import React, { createContext, useCallback, useContext, useEffect, useMemo, useState } from 'react';
import { DEMO_DONORS } from '../data/mock';
import { findMatchingDonors } from '../lib/matching';
import { sendOtp, verifyOtp, normalizePhone } from '../lib/sms';
import {
  loadDonors,
  loadRequests,
  loadUser,
  saveDonors,
  saveRequests,
  saveUser,
} from '../lib/storage';
import { BloodRequest, BloodType, MatchResult, PlanId, User, UserRole } from '../types';

interface AppState {
  ready: boolean;
  user: User | null;
  donors: User[];
  requests: BloodRequest[];
  lastOtpDemo?: string;
  sendLoginOtp: (phone: string) => Promise<boolean>;
  confirmOtp: (phone: string, code: string) => Promise<boolean>;
  completeProfile: (input: {
    name: string;
    role: UserRole;
    bloodType?: BloodType;
    city: string;
    lat: number;
    lng: number;
  }) => Promise<void>;
  createRequest: (input: Omit<BloodRequest, 'id' | 'requesterId' | 'requesterName' | 'role' | 'status' | 'matchedDonorIds' | 'createdAt'>) => Promise<{
    request: BloodRequest;
    matches: MatchResult[];
  }>;
  applyPlan: (plan: PlanId, boostRequestId?: string) => Promise<void>;
  toggleAvailability: () => Promise<void>;
  logout: () => Promise<void>;
  getMatchesFor: (request: BloodRequest) => MatchResult[];
}

const AppContext = createContext<AppState | null>(null);

function uid(prefix: string): string {
  return `${prefix}_${Date.now().toString(36)}_${Math.random().toString(36).slice(2, 7)}`;
}

export function AppProvider({ children }: { children: React.ReactNode }) {
  const [ready, setReady] = useState(false);
  const [user, setUser] = useState<User | null>(null);
  const [donors, setDonors] = useState<User[]>(DEMO_DONORS);
  const [requests, setRequests] = useState<BloodRequest[]>([]);
  const [lastOtpDemo, setLastOtpDemo] = useState<string | undefined>();

  useEffect(() => {
    (async () => {
      const [u, d, r] = await Promise.all([loadUser(), loadDonors(), loadRequests()]);
      setUser(u);
      setDonors(d);
      setRequests(r);
      setReady(true);
    })();
  }, []);

  const sendLoginOtp = useCallback(async (phone: string) => {
    const res = await sendOtp(phone);
    setLastOtpDemo(res.demoCode);
    return res.ok;
  }, []);

  const confirmOtp = useCallback(async (phone: string, code: string) => {
    const ok = await verifyOtp(phone, code);
    if (!ok) return false;
    const existing = user;
    if (existing && normalizePhone(existing.phone) === normalizePhone(phone)) {
      return true;
    }
    const draft: User = {
      id: uid('u'),
      phone: normalizePhone(phone),
      name: '',
      role: 'patient',
      city: 'Toshkent',
      lat: 41.2995,
      lng: 69.2401,
      available: true,
      plan: 'free',
      verified: true,
      createdAt: new Date().toISOString(),
    };
    setUser(draft);
    await saveUser(draft);
    return true;
  }, [user]);

  const completeProfile = useCallback(
    async (input: {
      name: string;
      role: UserRole;
      bloodType?: BloodType;
      city: string;
      lat: number;
      lng: number;
    }) => {
      if (!user) return;
      const next: User = {
        ...user,
        ...input,
        available: input.role === 'donor' ? true : user.available,
      };
      setUser(next);
      await saveUser(next);
      if (next.role === 'donor') {
        const merged = [next, ...donors.filter((d) => d.id !== next.id)];
        setDonors(merged);
        await saveDonors(merged);
      }
    },
    [user, donors],
  );

  const createRequest = useCallback(
    async (
      input: Omit<
        BloodRequest,
        'id' | 'requesterId' | 'requesterName' | 'role' | 'status' | 'matchedDonorIds' | 'createdAt'
      >,
    ) => {
      if (!user) throw new Error('Login required');
      const request: BloodRequest = {
        ...input,
        id: uid('r'),
        requesterId: user.id,
        requesterName: user.name,
        role: user.role,
        status: 'open',
        matchedDonorIds: [],
        createdAt: new Date().toISOString(),
      };
      const matches = findMatchingDonors(request, donors);
      request.matchedDonorIds = matches.slice(0, request.boosted ? 12 : 6).map((m) => m.donor.id);
      request.status = matches.length ? 'matched' : 'open';
      const next = [request, ...requests];
      setRequests(next);
      await saveRequests(next);
      return { request, matches };
    },
    [user, donors, requests],
  );

  const applyPlan = useCallback(
    async (plan: PlanId, boostRequestId?: string) => {
      if (!user) return;
      if (plan === 'boost' && boostRequestId) {
        const next = requests.map((r) =>
          r.id === boostRequestId
            ? { ...r, boosted: true, radiusKm: Math.max(r.radiusKm, 50) }
            : r,
        );
        setRequests(next);
        await saveRequests(next);
        return;
      }
      const nextUser: User = {
        ...user,
        plan,
        verified: plan === 'hospital_pro' ? true : user.verified,
      };
      setUser(nextUser);
      await saveUser(nextUser);
      if (nextUser.role === 'donor') {
        const merged = donors.map((d) => (d.id === nextUser.id ? nextUser : d));
        setDonors(merged);
        await saveDonors(merged);
      }
    },
    [user, requests, donors],
  );

  const toggleAvailability = useCallback(async () => {
    if (!user || user.role !== 'donor') return;
    const next = { ...user, available: !user.available };
    setUser(next);
    await saveUser(next);
    const merged = donors.map((d) => (d.id === next.id ? next : d));
    setDonors(merged);
    await saveDonors(merged);
  }, [user, donors]);

  const logout = useCallback(async () => {
    setUser(null);
    await saveUser(null);
  }, []);

  const getMatchesFor = useCallback(
    (request: BloodRequest) => findMatchingDonors(request, donors),
    [donors],
  );

  const value = useMemo(
    () => ({
      ready,
      user,
      donors,
      requests,
      lastOtpDemo,
      sendLoginOtp,
      confirmOtp,
      completeProfile,
      createRequest,
      applyPlan,
      toggleAvailability,
      logout,
      getMatchesFor,
    }),
    [
      ready,
      user,
      donors,
      requests,
      lastOtpDemo,
      sendLoginOtp,
      confirmOtp,
      completeProfile,
      createRequest,
      applyPlan,
      toggleAvailability,
      logout,
      getMatchesFor,
    ],
  );

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
}

export function useApp(): AppState {
  const ctx = useContext(AppContext);
  if (!ctx) throw new Error('useApp must be used within AppProvider');
  return ctx;
}
