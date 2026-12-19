import numpy as np

from src.q6_six_dimensional_covariant import build_covariant_complex
from src.q6_six_dimensional_hodge_star import (
    hodge_star_weights, weighted_hodge_matrices, weighted_refinement_report,
)


def test_star_weights_include_boundary_dual_cell_truncation():
    c = build_covariant_complex(2, flat=True)
    w0, w1, w2 = hodge_star_weights(c)
    assert w0.min() < w0.max()
    assert w1.min() < w1.max()
    assert w2.min() < w2.max()
    assert np.all(w0 > 0) and np.all(w1 > 0) and np.all(w2 > 0)


def test_weighted_hodge_operator_is_symmetric_psd():
    c = build_covariant_complex(1, flat=True)
    m0, m1, m2, sym = weighted_hodge_matrices(c)
    assert m0.shape == (3 * c.vertex_count, 3 * c.vertex_count)
    assert m1.shape == (3 * c.edge_count, 3 * c.edge_count)
    assert m2.shape == (3 * c.face_count, 3 * c.face_count)
    assert np.linalg.norm((sym - sym.T).toarray(), ord="fro") < 1e-10
    assert np.linalg.eigvalsh(sym.toarray()).min() > -1e-9


def test_weighted_report_has_reproducible_spectral_rows():
    report = weighted_refinement_report(levels=(1, 2))
    assert report["status"] == "NUMERIC_WEIGHTED_6D_CUBICAL_HODGE_STAR"
    assert len(report["rows"]) == 2
    for row in report["rows"]:
        assert len(row["lowest_six_weighted_eigenvalues"]) == 6
        assert row["symmetry_fro"] < 1e-10
        assert len(row["flat_connection_lowest_six_eigenvalues"]) == 6
        assert row["flat_min_abs_error"] < 1e-8
        assert np.isfinite(row["curved_min_shift_from_flat_min"])
        assert np.isfinite(row["curved_min_gap_to_pi2"])
        assert row["lowest_six_weighted_eigenvalues"][0] >= 0.0
        assert row["flat_connection_lowest_six_eigenvalues"][0] >= 0.0
