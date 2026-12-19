import numpy as np
from scipy.sparse import diags

from src.q6_six_dimensional_covariant import build_covariant_complex
from src.q6_discrete_weitzenboeck import (
    build_independent_curvature_matrix,
    build_independent_rough_matrix,
    discrete_weitzenboeck_report,
)
from src.q6_six_dimensional_hodge_star import hodge_star_weights


def sparse_fro(matrix):
    return float(np.linalg.norm(matrix.data))


def test_independent_rough_energy_is_symmetric_positive_semidefinite():
    c = build_covariant_complex(1)
    B = build_independent_rough_matrix(c)
    assert sparse_fro(B-B.T) < 1e-10
    assert np.linalg.eigvalsh(B.toarray()).min() > -1e-8


def test_curvature_action_is_nonzero_and_mass_self_adjoint():
    c = build_covariant_complex(2)
    C = build_independent_curvature_matrix(c)
    _w0, w1, _w2 = hodge_star_weights(c)
    mass = np.repeat(w1, 3)
    root = diags(np.sqrt(mass), format="csr")
    invroot = diags(1.0/np.sqrt(mass), format="csr")
    Csym = root @ C @ invroot
    assert sparse_fro(C) > 1e-5
    assert sparse_fro(Csym-Csym.T) < 1e-8


def test_report_compares_three_independent_operators():
    report = discrete_weitzenboeck_report(levels=(1,2))
    assert report["status"] == "NUMERIC_EXPLORATORY_DISCRETE_WEITZENBOECK_SPLIT"
    assert len(report["rows"]) == 2
    for row in report["rows"]:
        assert row["hodge_symmetry_fro"] < 1e-8
        assert row["rough_symmetry_fro"] < 1e-8
        assert row["curvature_symmetry_fro"] < 1e-8
        assert row["curvature_fro"] > 0
        assert np.isfinite(row["full_relative_split_residual"])
        assert row["flat_curvature_fro"] < 1e-10
        assert np.isfinite(row["flat_relative_split_residual"])
