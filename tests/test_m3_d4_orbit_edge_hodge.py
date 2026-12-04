from audits.audit_m3_d4_orbit_edge_hodge import run_audit


def test_m3_d4_orbit_edge_hodge_is_an_exact_chain_complex():
    result = run_audit()
    assert result["counts"]["vertices"] == 64
    assert result["counts"]["edges"] == 256
    assert result["counts"]["labelled_square_2_cells"] == 384
    assert result["counts"]["distinct_square_vertex_sets"] == 352
    assert result["counts"]["vertex_sets_with_multiple_cyclic_cells"] == 32
    assert result["counts"]["max_cyclic_cells_per_vertex_set"] == 2
    assert result["boundary"]["B1_shape"] == [64, 256]
    assert result["boundary"]["B2_shape"] == [256, 384]
    assert result["boundary"]["rank_B1"] == 63
    assert result["boundary"]["rank_B2"] == 190
    assert result["boundary"]["B1B2_zero"]
    assert result["boundary"]["beta1"] == 3
    assert result["D4"]["order"] == 8
    assert result["D4"]["all_eight_signed_chain_maps_exact"]


def test_every_reported_edge_hodge_eigenspace_is_d4_invariant():
    result = run_audit()
    for eigenspace in result["edge_hodge"]["eigenspaces"].values():
        assert eigenspace["D4_invariant"]
    for eigenspace in result["coexact_hodge"]["eigenspaces"].values():
        assert eigenspace["D4_invariant"]


def test_exact_edge_hodge_spectra_and_absence_of_five_mode_coexact_sector():
    result = run_audit()
    full = result["edge_hodge"]["positive_spectrum"]
    coexact = result["coexact_hodge"]["positive_spectrum"]
    assert full == [
        {"eigenvalue": "2", "multiplicity": 14},
        {"eigenvalue": "4", "multiplicity": 25},
        {"eigenvalue": "6", "multiplicity": 40},
        {"eigenvalue": "8", "multiplicity": 69},
        {"eigenvalue": "10", "multiplicity": 70},
        {"eigenvalue": "12", "multiplicity": 31},
        {"eigenvalue": "14", "multiplicity": 4},
    ]
    assert coexact == [
        {"eigenvalue": "2", "multiplicity": 11},
        {"eigenvalue": "4", "multiplicity": 20},
        {"eigenvalue": "6", "multiplicity": 29},
        {"eigenvalue": "8", "multiplicity": 50},
        {"eigenvalue": "10", "multiplicity": 53},
        {"eigenvalue": "12", "multiplicity": 24},
        {"eigenvalue": "14", "multiplicity": 3},
    ]
    assert result["five_dimensional_positive_eigenspaces"] == []


def test_coexact_inverse_trace_excludes_harmonic_modes():
    result = run_audit()
    coexact = result["coexact_hodge"]
    assert coexact["zero_multiplicity"] == 66
    assert coexact["gauge_zero_modes"] == 63
    assert coexact["harmonic_zero_modes"] == 3
    assert coexact["positive_subspace_inverse_trace"] == "12221/420"
    assert coexact["positive_subspace_inverse_trace_float"] == 29.097619047619048
