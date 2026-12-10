from scripts.audit_psu_q6_tetrad_frame_topology import (
    audit,
    quotient_c2_mod2_betti,
    regular_c2_6_holonomy_possible,
)


def test_any_lorentz_frame_bundle_has_at_most_one_mod_two_cycle():
    assert quotient_c2_mod2_betti(False) == 1
    assert quotient_c2_mod2_betti(True) == 0
    result = audit()
    assert result["b1_frame_bundle_max"] == 1
    assert result["b1_frame_bundle_min"] == 0


def test_tetrad_frame_bundle_cannot_support_regular_six_holonomy():
    assert not regular_c2_6_holonomy_possible(1)
    assert not regular_c2_6_holonomy_possible(0)
    assert regular_c2_6_holonomy_possible(6)


def test_negative_betti_number_is_rejected():
    try:
        regular_c2_6_holonomy_possible(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative Betti number must be rejected")
