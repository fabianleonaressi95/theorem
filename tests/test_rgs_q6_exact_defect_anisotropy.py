import numpy as np
from scipy.sparse import eye

from scripts.audit_rgs_q6_exact_defect_anisotropy import defect_structure_analysis


def test_triplet_restricted_defect_rank_spectrum_and_anisotropy():
    # Four independent defect directions in the six-dimensional triplet domain.
    RY = np.zeros((8, 6))
    RY[0, 0] = 1.0
    RY[1, 1] = 2.0
    RY[2, 2] = 3.0
    RY[3, 3] = 4.0
    RY[4, 4] = 0.5
    G = np.eye(6)
    result = defect_structure_analysis(eye(8, format="csc"), G, RY)

    assert result["rank"] == 5
    assert len(result["singular_values_descending"]) == 6
    assert result["singular_values_descending"] == sorted(
        result["singular_values_descending"], reverse=True
    )
    assert np.allclose(result["A"]["defect_eigenvalues"], [1.0, 4.0, 9.0])
    assert np.allclose(result["B"]["defect_eigenvalues"], [0.0, 0.25, 16.0])
    assert result["A"]["relative_anisotropy_frobenius_over_trace"] > 0.0
    assert result["B"]["relative_anisotropy_frobenius_over_trace"] > 0.0


def test_defect_anisotropy_is_invariant_under_global_column_scaling():
    rng = np.random.default_rng(20261204)
    RY = rng.normal(size=(10, 6))
    G = np.diag([1.0, 1.2, 0.8, 1.1, 0.9, 1.3])
    M0 = eye(10, format="csc")
    a = defect_structure_analysis(M0, G, RY)
    b = defect_structure_analysis(M0, G, 3.7 * RY)

    assert a["rank"] == b["rank"]
    assert np.allclose(
        np.asarray(b["singular_values_descending"]),
        3.7 * np.asarray(a["singular_values_descending"]),
        rtol=1e-10, atol=1e-10,
    )
    for sector in ("A", "B"):
        assert np.isclose(
            a[sector]["relative_anisotropy_frobenius_over_trace"],
            b[sector]["relative_anisotropy_frobenius_over_trace"],
            rtol=1e-10, atol=1e-10,
        )
        assert np.isclose(a[sector]["tr_D2"] * 3.7**4,
                          b[sector]["tr_D2"], rtol=1e-9, atol=1e-9)
