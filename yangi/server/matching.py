"""Donorlarni so‘rovga moslash."""

from __future__ import annotations

from typing import Any

from .blood import can_donate
from .geo import distance_km


def find_matching_donors(request: dict[str, Any], donors: list[dict[str, Any]]) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for donor in donors:
        if donor.get("role") != "donor" or not donor.get("available") or not donor.get("bloodType"):
            continue
        dist = distance_km(
            float(request["lat"]),
            float(request["lng"]),
            float(donor["lat"]),
            float(donor["lng"]),
        )
        compatible = can_donate(donor["bloodType"], request["bloodType"])
        if compatible and dist <= float(request["radiusKm"]):
            results.append(
                {
                    "donor": donor,
                    "distanceKm": round(dist, 2),
                    "compatible": True,
                }
            )

    def sort_key(item: dict[str, Any]) -> tuple[int, float]:
        boost = 0 if item["donor"].get("plan") == "donor_plus" else 1
        return (boost, item["distanceKm"])

    results.sort(key=sort_key)
    return results
