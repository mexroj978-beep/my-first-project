from yangi.server.blood import can_donate
from yangi.server.geo import distance_km
from yangi.server.matching import find_matching_donors
from yangi.server.store import DEMO_DONORS


def test_o_neg_only_from_o_neg():
    assert can_donate("O-", "O-")
    assert not can_donate("O+", "O-")
    assert not can_donate("A+", "O-")


def test_ab_pos_accepts_all():
    for donor in ["O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"]:
        assert can_donate(donor, "AB+")


def test_distance_same_point():
    assert distance_km(41.3, 69.2, 41.3, 69.2) < 0.001


def test_find_matching_donors_toshkent_o_neg():
    request = {
        "bloodType": "O-",
        "lat": 41.3,
        "lng": 69.25,
        "radiusKm": 50,
    }
    matches = find_matching_donors(request, DEMO_DONORS)
    assert matches
    assert all(m["compatible"] for m in matches)
    assert all(m["donor"]["bloodType"] in ("O-",) for m in matches)
    # Donor Plus (Aziza) birinchi
    assert matches[0]["donor"]["id"] == "d1"


def test_radius_excludes_samarqand():
    request = {
        "bloodType": "AB+",
        "lat": 41.3,
        "lng": 69.25,
        "radiusKm": 15,
    }
    matches = find_matching_donors(request, DEMO_DONORS)
    ids = {m["donor"]["id"] for m in matches}
    assert "d5" not in ids
