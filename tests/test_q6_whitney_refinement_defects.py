import numpy as np
import pytest

from scripts.audit_q6_whitney_hodge_transport import build_whitney_prolongations
from scripts.audit_q6_whitney_refinement_defects import (
    _build_data,
    _exact_part,
    _mass_norm,
    general_energy_identity_residual,
    refinement_defect_report,
)


@pytest.fixture(scope="module")
def report():
    return refinement_defect_report(2)


@pytest.fixture(scope="module")
def data():
    return _build_data(2)


def test_prolongation_shapes_and_counts(report):
    assert report["prolongation_shapes"] == [[496, 64], [1344, 192], [960, 240]]
    assert report["coarse_cell_counts"] == [64, 192, 240]
    assert report["fine_cell_counts"] == [496, 1344, 960]


def test_commutation_defects_are_exactly_zero(report):
    for k in (0, 1):
        entry = report["commutation"][f"eps_comm_{k}"]
        assert entry["spectral"] == 0.0
        assert entry["frobenius"] == 0.0
        assert entry["max_abs"] == 0.0
        assert entry["mass_induced"] == 0.0


def test_isometry_defects_at_roundoff(report):
    for k in range(3):
        entry = report["isometry"][f"eps_iso_{k}"]
        assert entry["spectral"] < 1e-13
        assert entry["pencil_max_abs_dev_from_one"] < 1e-12
        assert entry["mass_weighted_spectral"] < 1e-13


def test_codifferential_defect_four_norms(report):
    norms = report["codifferential_defect"]["norms"]
    # R is a genuine O(1) defect under every norm convention; the four
    # values are different measures and must not be conflated.
    assert norms["frobenius"] == pytest.approx(45.018, abs=1e-2)
    assert norms["spectral"] == pytest.approx(6.7337, abs=1e-3)
    assert norms["mass_weighted_frobenius"] == pytest.approx(17.2564, abs=1e-2)
    assert norms["mass_induced"] == pytest.approx(1.7692, abs=1e-3)
    assert report["codifferential_defect"]["R_is_nonzero"] is True


def test_orthogonality_defect_vanishishes(report):
    # Exact algebraic identity I_0^T M_0f R = 0 under commutation and
    # isometry; the residual is floating-point roundoff only.
    entry = report["orthogonality"]["eps_perp"]
    assert entry["spectral"] < 1e-12
    assert entry["max_abs"] < 1e-12
    assert entry["mass_induced"] < 1e-12


def test_hodge_energy_identity(report):
    # I_1^T A_{1,f} I_1 - A_{1,c} = R^T M_{0,f} R under exact hypotheses.
    assert report["energy_identity"]["residual_frobenius"] < 1e-10


def test_general_energy_identity_with_broken_hypotheses():
    # Pure algebra: the defect-expanded identity must hold even when all
    # prolongations are perturbed and every hypothesis fails.
    assert general_energy_identity_residual(2) < 1e-8


def test_coclosed_fields_have_zero_codifferential_defect(data):
    # ker(delta_c) subset ker(R): co-closed coarse fields prolong to
    # exactly co-closed fine fields.
    R, delta_c = data["R"], data["delta_c"]
    Mc1, Mf0 = data["Mc"][1], data["Mf"][0]
    sv = np.linalg.svd(delta_c, compute_uv=False)
    rank = int(np.sum(sv > sv[0] * 1e-10))
    _, _, vt = np.linalg.svd(delta_c)
    ns = vt[rank:]
    rng = np.random.default_rng(0)
    for _ in range(3):
        c = ns.T @ rng.standard_normal(ns.shape[0])
        assert _mass_norm(R @ c, Mf0) / _mass_norm(c, Mc1) < 1e-10


def test_R_factors_through_exact_component(data):
    # R(c) = R(Pi_exact c): the defect lives entirely on im(d_{0,c}).
    R, dc0, Mc1 = data["R"], data["dc"][0], data["Mc"][1]
    rng = np.random.default_rng(1)
    for _ in range(4):
        c = rng.standard_normal(R.shape[1])
        ce = _exact_part(c, dc0, Mc1)
        assert np.linalg.norm(R @ c - R @ ce) < 1e-10 * max(
            np.linalg.norm(R @ c), 1.0)


def test_codifferential_intertwining_factorization(report):
    # delta_f I_1 = J delta_c for an explicit degree-0 map J, hence
    # R = (J - I_0) delta_c and ker(delta_c) subset ker(R). This is the
    # algebraic reason co-closed fields prolong to co-closed fields.
    tw = report["codifferential_intertwining"]
    assert tw["delta_f_I1_equals_J_delta_c_residual"] < 1e-10
    assert tw["flux_intertwining_residual"] < 1e-10
    assert tw["R_equals_J_minus_I0_times_delta_c_residual"] < 1e-10


def test_kernel_analysis_consistency(report):
    ka = report["kernel_analysis"]
    assert ka["rank_R"] == 62
    assert ka["dim_domain"] == 192
    assert ka["dim_ker_delta_c"] == 129
    assert ka["dim_im_d0c"] == 63
    assert ka["coclosed_relative_defect_max"] < 1e-10
    assert ka["exact_factorization_residual_max"] < 1e-10
    assert ka["R_spectral_gap_ratio"] > 1e6


def test_invalid_refinement_rejected():
    with pytest.raises(ValueError):
        refinement_defect_report(1)
    with pytest.raises(ValueError):
        refinement_defect_report(0)


def test_prolongations_match_integer_scaled_whitney_maps():
    # The merged build_whitney_prolongations returns the actual
    # fractional interpolants; entries are multiples of 1/n^2.
    _, _, P0, P1, P2 = build_whitney_prolongations(2)
    for P in (P0, P1, P2):
        scaled = np.asarray(P.toarray() if hasattr(P, "toarray") else P) * 4
        assert np.allclose(scaled, np.round(scaled))
