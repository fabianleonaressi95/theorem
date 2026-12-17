import numpy as np

from src.q6_six_dimensional_covariant import (
    build_covariant_complex,
    refinement_report,
)


def test_level_one_is_exactly_the_q6_two_skeleton():
    c = build_covariant_complex(1, flat=True)
    assert (c.vertex_count, c.edge_count, c.face_count) == (64, 192, 240)
    assert c.d0.shape == (576, 192)
    assert c.d1.shape == (720, 576)


def test_flat_connection_is_a_covariant_cochain_complex():
    c = build_covariant_complex(1, flat=True)
    assert np.linalg.norm((c.d1 @ c.d0).toarray(), ord="fro") < 1e-10
    L = c.laplacian_degree_one()
    assert np.linalg.norm((L-L.T).toarray(), ord="fro") < 1e-10
    assert np.linalg.eigvalsh(L.toarray()).min() > -1e-9


def test_smooth_nonabelian_connection_has_holonomy_obstruction():
    c = build_covariant_complex(1, flat=False)
    defect = c.d1d0_holonomy_defect_norm()
    face_defect = c.holonomy_defect_norm()
    assert defect > 1e-5
    assert abs(defect-face_defect) < 1e-9
    L = c.laplacian_degree_one()
    assert np.linalg.norm((L-L.T).toarray(), ord="fro") < 1e-9
    assert np.linalg.eigvalsh(L.toarray()).min() > -1e-8


def test_refinement_to_n2_preserves_six_dimensional_cell_counts():
    c = build_covariant_complex(2, flat=True)
    assert (c.vertex_count, c.edge_count, c.face_count) == (729, 4374, 10935)
    assert c.d0.shape == (13122, 2187)
    assert c.d1.shape == (32805, 13122)


def test_report_contains_spectral_refinement_and_epistemic_limits():
    r = refinement_report(levels=(1, 2))
    assert r["status"] == "NUMERIC_6D_COVARIANT_CUBICAL_HODGE_REFINEMENT"
    assert len(r["rows"]) == 2
    for row in r["rows"]:
        assert row["d1d0_fro"] > 1e-5
        assert row["d1d0_holonomy_match_abs"] < 1e-8
        assert row["laplacian_min_eigenvalue_estimate"] >= 0.0
        assert len(row["lowest_six_eigenvalues"]) == 6
    assert any("NOT YET IMPLEMENTED" in s for s in r["epistemic_limits"])
