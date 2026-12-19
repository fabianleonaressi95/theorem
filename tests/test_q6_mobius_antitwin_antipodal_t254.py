from scripts.audits.q6_mobius_antitwin_antipodal_t254 import audit


def test_connected_signed_double_cover_has_mobius_monodromy():
    result = audit()
    cover = result["signed_cover"]
    assert cover["degree"] == 2
    assert cover["connected"] is True
    assert cover["one_base_loop_endpoint"] == 12
    assert cover["two_base_loops_endpoint"] == 0
    assert cover["monodromy"] == -1


def test_antipodal_lift_squares_to_twin_exchange():
    result = audit()
    antipode = result["antipodal_lift"]
    assert antipode["order"] == 4
    assert antipode["square"] == "deck exchange j -> j+12"


def test_dihedral_action_lifts_equivariantly():
    result = audit()
    lift = result["equivariant_lift"]
    assert lift["base_group_order"] == 12
    assert lift["number_of_lifts"] == 24
    assert lift["kernel_order"] == 2
    assert lift["deck_exchange_central"] is True


def test_t253_meridian_pairing_is_preserved_and_physics_not_overclaimed():
    result = audit()
    assert result["T253_linking_input"]["local_meridians"] == 12
    assert result["T253_linking_input"]["all_mod2_pairings_odd"] is True
    assert result["scope"]["Kerr_metric_or_horizon_realization"] == "OPEN"
    assert result["scope"]["smooth_geometric_throat"] == "OPEN"
