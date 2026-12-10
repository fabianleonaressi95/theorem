from scripts.audit_psu_q6_transition_operator_derivation import (
    audit_label_involutions,
    audit_sheet_exchange,
    audit_six_coordinate_flips,
    audit_spherical_spin_holonomy,
)


def test_known_label_involutions_are_not_transitive():
    result = audit_label_involutions()
    assert result["orbit_count"] == 20
    assert result["transitive"] is False


def test_sheet_exchange_does_not_make_action_transitive():
    result = audit_sheet_exchange()
    assert result["carrier_size"] == 128
    assert result["orbit_count"] == 40
    assert result["transitive"] is False


def test_coordinate_flips_are_regular_but_only_kinematic():
    result = audit_six_coordinate_flips()
    assert result["generator_count"] == 6
    assert result["free_transitive"] is True
    assert result["physical_derivation"] is False


def test_radial_spin_holonomy_is_generically_not_an_involution():
    result = audit_spherical_spin_holonomy()
    assert result[0]["W_squared_is_identity"] is True
    assert result[1]["W_squared_is_identity"] is True
    assert result[2]["W_squared_is_identity"] is False
    assert result[3]["W_squared_is_identity"] is False
