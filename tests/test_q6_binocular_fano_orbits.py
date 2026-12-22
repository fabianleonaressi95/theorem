from scripts.audit_q6_binocular_fano_orbits import (
    build_audit, gl3_matrices, stabilizer_of_chi, orbit, LINE, OUTSIDE
)


def test_gl3_and_character_stabilizer_orders():
    assert len(gl3_matrices()) == 168
    assert len(stabilizer_of_chi()) == 24


def test_local_stabilizer_is_transitive_on_fano_fibres():
    group = stabilizer_of_chi()
    assert orbit(group, LINE[0]) == set(LINE)
    assert orbit(group, OUTSIDE[0]) == set(OUTSIDE)


def test_exact_24_mixed_vectors_split_into_two_12_orbits():
    data = build_audit()
    assert data["candidate_counts"] == {
        "all_nonzero_v_with_global_character_one": 32,
        "mixed": 24,
        "pure_left": 4,
        "pure_right": 4,
    }
    assert [o["size"] for o in data["mixed_orbits"]] == [12, 12]
    assert data["eye_exchange"] == "A <-> B"


def test_imbalance_is_exchange_odd_orbit_discriminator():
    data = build_audit()
    assert [o["imbalance_D"] for o in data["mixed_orbits"]] == [1, -1]


def test_local_quaternion_algebra_does_not_supply_cross_eye_selector():
    data = build_audit()
    q = data["quaternionic_scope"]
    assert q["internal_multiplication_selects_A_or_B"] is False
    assert q["status"] == "NO_SELECTOR_FROM_LOCAL_QUATERNION_MULTIPLICATION"
