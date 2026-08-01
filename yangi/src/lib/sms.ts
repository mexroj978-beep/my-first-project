/** Dev rejimida SMS o‘rniga lokal OTP. Keyinroq Eskiz / Playmobile ulanadi. */
const otpStore = new Map<string, { code: string; expires: number }>();

export function normalizePhone(phone: string): string {
  const digits = phone.replace(/\D/g, '');
  if (digits.startsWith('998') && digits.length === 12) return `+${digits}`;
  if (digits.length === 9) return `+998${digits}`;
  if (digits.startsWith('0') && digits.length === 10) return `+998${digits.slice(1)}`;
  return phone.startsWith('+') ? phone : `+${digits}`;
}

export async function sendOtp(phone: string): Promise<{ ok: boolean; demoCode?: string }> {
  const normalized = normalizePhone(phone);
  const code = String(Math.floor(100000 + Math.random() * 900000));
  otpStore.set(normalized, { code, expires: Date.now() + 5 * 60 * 1000 });
  // Production: SMS gateway API
  return { ok: true, demoCode: code };
}

export async function verifyOtp(phone: string, code: string): Promise<boolean> {
  const normalized = normalizePhone(phone);
  const entry = otpStore.get(normalized);
  if (!entry) return false;
  if (Date.now() > entry.expires) {
    otpStore.delete(normalized);
    return false;
  }
  const ok = entry.code === code.trim();
  if (ok) otpStore.delete(normalized);
  return ok;
}
