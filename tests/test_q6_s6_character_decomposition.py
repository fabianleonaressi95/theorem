from src.q6_s6_character_decomposition import (
    exact_s6_decomposition,
    irreducible_character,
)


def test_s6_irreducible_dimensions_and_sign_character():
    assert irreducible_character((6,), (1, 1, 1, 1, 1, 1)) == 1
    assert irreducible_character((5, 1), (1, 1, 1, 1, 1, 1)) == 5
    assert irreducible_character((1, 1, 1, 1, 1, 1), (2, 2, 2)) == -1


def test_exact_cochain_and_cohomology_decomposition_dimensions():
    report = exact_s6_decomposition()
    assert report["status"] == "EXACT_CHARACTER_DECOMPOSITION"
    assert report["class_count"] == 11
    assert report["cochain_dimensions"] == [320, 960, 1200]
    assert report["cohomology_dimensions"] == {"H0": 5, "H1": 0, "H2": 555}


def test_h2_irreducible_multiplicities_are_nonnegative_and_exact():
    report = exact_s6_decomposition()
    h2 = report["cohomology_irreducibles"]["H2"]
    assert h2 == {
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
