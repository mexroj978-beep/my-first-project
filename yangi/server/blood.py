"""Qon guruhi mosligi."""

from __future__ import annotations

from typing import Literal

BloodType = Literal["O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"]

BLOOD_TYPES: list[BloodType] = [
    "O-",
    "O+",
    "A-",
    "A+",
    "B-",
    "B+",
    "AB-",
    "AB+",
]

COMPATIBLE_DONORS: dict[BloodType, list[BloodType]] = {
    "O-": ["O-"],
    "O+": ["O-", "O+"],
    "A-": ["O-", "A-"],
    "A+": ["O-", "O+", "A-", "A+"],
    "B-": ["O-", "B-"],
    "B+": ["O-", "O+", "B-", "B+"],
    "AB-": ["O-", "A-", "B-", "AB-"],
    "AB+": ["O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"],
}


def can_donate(donor_type: BloodType, recipient_type: BloodType) -> bool:
    return donor_type in COMPATIBLE_DONORS[recipient_type]
