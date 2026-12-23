from src.q6_s6_flat_hodge_spectrum import flat_hodge_spectral_audit


def test_flat_hodge_spectrum_has_expected_cell_dimensions_and_harmonics():
    report = flat_hodge_spectral_audit()
    assert report["status"] == "NUMERIC_S6_ISOTYPIC_SPECTRAL_AUDIT"
    degrees = report["degrees"]
    assert degrees["degree_0"]["matrix_dimension_scalar"] == 64
    assert degrees["degree_1"]["matrix_dimension_scalar"] == 192
    assert degrees["degree_2"]["matrix_dimension_scalar"] == 240
    assert degrees["degree_0"]["zero_eigenspace_scalar_dimension"] == 1
    assert degrees["degree_1"]["zero_eigenspace_scalar_dimension"] == 0
    assert degrees["degree_2"]["zero_eigenspace_scalar_dimension"] == 111


def test_harmonic_h2_matches_exact_character_decomposition():
    report = flat_hodge_spectral_audit()
    harmonic_h2 = report["degrees"]["degree_2"]["eigenspaces"][0]["irreducibles"]
    assert harmonic_h2 == {
        "5 1": {"multiplicity": 4, "irrep_dimension": 5},
        "4 2": {"multiplicity": 6, "irrep_dimension": 9},
        "4 1 1": {"multiplicity": 9, "irrep_dimension": 10},
        "3 3": {"multiplicity": 2, "irrep_dimension": 5},
        "3 2 1": {"multiplicity": 12, "irrep_dimension": 16},
        "3 1 1 1": {"multiplicity": 10, "irrep_dimension": 10},
        "2 2 2": {"multiplicity": 3, "irrep_dimension": 5},
        "2 2 1 1": {"multiplicity": 6, "irrep_dimension": 9},
        "2 1 1 1 1": {"multiplicity": 4, "irrep_dimension": 5},
    }
