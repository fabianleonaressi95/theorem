import numpy as np

from scripts.audit_pellis_weyl_cube_graph_no_go import (
    audit,
    cube_graph_operator,
    expected_cube_spectrum,
)


def test_cube_graph_pauli_operator_is_hermitian():
    D = cube_graph_operator()
    assert D.shape == (16, 16)
    assert np.linalg.norm(D - D.conj().T) < 1e-12


def test_cube_graph_spectrum_matches_exact_character_sectors():
    D = cube_graph_operator()
    actual = np.linalg.eigvalsh(D)
    expected = expected_cube_spectrum()
    assert np.max(np.abs(actual - expected)) < 1e-10


def test_baseline_has_no_pellis_cubic_intertwiner():
    report = audit()
    assert report["status"] == "PASS"
    assert report["minimum_spectral_distance_to_M_T_roots"] > 1e-8
    assert report["intertwiner_test"].startswith("FAILS_FOR_THIS_BASELINE")
