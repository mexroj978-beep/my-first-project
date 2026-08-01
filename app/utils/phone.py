"""Telefon raqamini normalizatsiya qilish (O'zbekiston)."""
import re


def normalize_phone(phone: str | None) -> str | None:
    """Raqamni 998XXXXXXXXX (12 raqam) formatiga keltiradi.

    Milliy raqam 9 xonali: operator/hudud kodi (90, 91, 93, 94, 95, 97, 98, 99,
    88, 77, 33, 71 ...) + 7 raqam.
    """
    if not phone:
        return None
    digits = re.sub(r"\D", "", phone.strip())
    if digits.startswith("00"):  # xalqaro prefiks: 00998...
        digits = digits[2:]
    if len(digits) == 12 and digits.startswith("998"):
        return digits
    if len(digits) == 10 and digits.startswith("8"):  # eski format: 8 90 123 45 67
        digits = digits[1:]
    if len(digits) == 9 and not digits.startswith("0"):
        return "998" + digits
    return None


def format_phone(phone: str) -> str:
    """Saqlash/ko'rsatish uchun +998 XX XXX XX XX."""
    n = normalize_phone(phone)
    if not n or len(n) != 12:
        return phone.strip()
    return f"+{n[:3]} {n[3:5]} {n[5:8]} {n[8:10]} {n[10:12]}"


def phones_match(a: str | None, b: str | None) -> bool:
    na, nb = normalize_phone(a), normalize_phone(b)
    return bool(na and nb and na == nb)
