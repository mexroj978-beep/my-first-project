"""Telefon normalizatsiya testlari."""
import pytest

from app.utils.phone import format_phone, normalize_phone, phones_match


def test_normalize_uz_9_digits():
    assert normalize_phone("901234567") == "998901234567"


def test_normalize_uz_full():
    assert normalize_phone("+998 90 123 45 67") == "998901234567"


@pytest.mark.parametrize("prefix", ["90", "91", "93", "94", "95", "97", "98", "99", "88", "77", "33", "71"])
def test_normalize_all_uz_operator_prefixes(prefix):
    assert normalize_phone(f"{prefix}1234567") == f"998{prefix}1234567"


@pytest.mark.parametrize("raw", [
    "+998901234567",
    "998901234567",
    "00998901234567",
    "8 90 123 45 67",
    "(90) 123-45-67",
])
def test_normalize_accepts_common_formats(raw):
    assert normalize_phone(raw) == "998901234567"


@pytest.mark.parametrize("raw", ["", None, "12345", "012345678", "9012345678901234"])
def test_normalize_rejects_invalid(raw):
    assert normalize_phone(raw) is None


def test_phones_match():
    assert phones_match("+998901234567", "90 123 45 67")
    assert phones_match("+998 33 123 45 67", "331234567")
    assert not phones_match("+998901234567", "909999999")


def test_format_phone():
    assert format_phone("901234567") == "+998 90 123 45 67"
    assert format_phone("331234567") == "+998 33 123 45 67"
