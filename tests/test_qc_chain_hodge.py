"""Tests for models/qc_chain_hodge.py — the filled 2x2 square complex.

Spectrum reference (computed exactly for the oriented square):
    Delta0 eigenvalues: 0, 2, 2, 4        (beta0 = 1)
    Delta1 eigenvalues: 2, 2, 4, 4        (beta1 = 0, positive definite)
    Delta2 eigenvalues: 4                 (beta2 = 0)
An earlier draft claimed Delta1 eigenvalues 1 and 4; that was wrong.
"""
import numpy as np
import pytest

from models.qc_chain_hodge import (
    CellComplex,
    benchmark_complex,
    betti_sparse,
    check_chain_identity,
    coherence,
    coherence_threshold_energy,
    edge_energy,
    edge_energy_sparse,
    flip_edge_orientation,
    hodge_decomposition,
    hodge_laplacians,
    hodge_laplacians_sparse,
    spectral_analysis,
    square_complex,
    square_grid_complex,
    transform_cochain_under_flip,
    unfilled_square_complex,
    uniform_flow_energy,
    validate_boundary_matrices,
)


@pytest.fixture(scope="module")
def square():
    return square_complex()


# ---------------------------------------------------------------------------
# Complex structure and chain identity
# ---------------------------------------------------------------------------

def test_square_dimensions(square):
    assert square.B1.shape == (4, 4)
    assert square.B2.shape == (4, 1)
    assert len(square.edges) == 4 and len(square.faces) == 1


def test_chain_identity_holds(square):
    assert check_chain_identity(square.B1, square.B2) == 0.0
    np.testing.assert_array_equal(square.B1 @ square.B2,
                                  np.zeros((4, 1)))


def test_boundary_matrices_entries(square):
    # Each edge column of B1 has one -1 (tail) and one +1 (head).
    for e in range(4):
        col = square.B1[:, e]
        assert sorted(col) == [-1.0, 0.0, 0.0, 1.0]
    # Face boundary is +1 on every edge (counterclockwise orientation).
    assert np.all(square.B2[:, 0] == 1.0)


# ---------------------------------------------------------------------------
# Hodge Laplacians and spectrum
# ---------------------------------------------------------------------------

def test_hodge_laplacian_formulas(square):
    D0, D1, D2 = hodge_laplacians(square.B1, square.B2)
    B1, B2 = square.B1, square.B2
    np.testing.assert_allclose(D0, B1 @ B1.T)
    np.testing.assert_allclose(D1, B1.T @ B1 + B2 @ B2.T)
    np.testing.assert_allclose(D2, B2.T @ B2)
    # Delta1 is symmetric positive definite on the filled square.
    np.testing.assert_allclose(D1, D1.T)
    assert np.all(np.linalg.eigvalsh(D1) > 0)


def test_spectrum_matches_reference(square):
    rep = spectral_analysis(square.B1, square.B2)
    np.testing.assert_allclose(rep.eigenvalues["Delta0"],
                               [0, 2, 2, 4], atol=1e-10)
    np.testing.assert_allclose(rep.eigenvalues["Delta1"],
                               [2, 2, 4, 4], atol=1e-10)
    np.testing.assert_allclose(rep.eigenvalues["Delta2"], [4.0], atol=1e-10)


def test_betti_numbers(square):
    rep = spectral_analysis(square.B1, square.B2)
    assert rep.betti == (1, 0, 0)
    assert rep.nullities == {"Delta0": 1, "Delta1": 0, "Delta2": 0}
    # Contractible complex: rank(B1) = n_vertices - 1 = 3, rank(B2) = 1.
    assert rep.ranks["B1"] == 3 and rep.ranks["B2"] == 1


def test_delta1_has_no_unit_or_four_only_spectrum(square):
    # Regression guard for the incorrect draft claim {1, 4}.
    w = spectral_analysis(square.B1, square.B2).eigenvalues["Delta1"]
    assert set(np.round(w, 8)) == {2.0, 4.0}
    assert 1.0 not in w


# ---------------------------------------------------------------------------
# Edge-flow energy and coherence
# ---------------------------------------------------------------------------

def _flows():
    return {
        "uniform": np.ones(4),
        "imbalanced": np.array([2.0, 1.0, 0.5, -0.5]),
        "alternating": np.array([1.0, -1.0, 1.0, -1.0]),
        "single_edge": np.array([1.0, 0.0, 0.0, 0.0]),
    }


@pytest.mark.parametrize("name", ["uniform", "imbalanced", "alternating",
                                  "single_edge"])
def test_edge_energy_positive_and_quadratic(square, name):
    D1 = hodge_laplacians(square.B1, square.B2)[1]
    f = _flows()[name]
    E = edge_energy(f, D1)
    assert E > 0
    # Quadratic form: E(2f) = 4 E(f).
    assert edge_energy(2 * f, D1) == pytest.approx(4 * E)
    # Zero flow has zero energy.
    assert edge_energy(np.zeros(4), D1) == 0.0


def test_uniform_flow_energy_analytic(square):
    D1 = hodge_laplacians(square.B1, square.B2)[1]
    # 1^T Delta1 1 = 16  =>  E = 8 for unit amplitude.
    assert uniform_flow_energy(D1, amplitude=1.0) == pytest.approx(8.0)
    assert uniform_flow_energy(D1, amplitude=2.0) == pytest.approx(32.0)


def test_coherence_decays_with_energy(square):
    D1 = hodge_laplacians(square.B1, square.B2)[1]
    beta = 0.5
    for name, f in _flows().items():
        C = coherence(f, beta, Delta1=D1)
        assert 0.0 < C <= 1.0
        assert C == pytest.approx(np.exp(-beta * edge_energy(f, D1)))
    # Higher energy flow must have lower coherence at fixed beta.
    energies = {k: edge_energy(v, D1) for k, v in _flows().items()}
    cmin = min(_flows(), key=lambda k: energies[k])
    cmax = max(_flows(), key=lambda k: energies[k])
    assert coherence(_flows()[cmax], beta, Delta1=D1) < \
        coherence(_flows()[cmin], beta, Delta1=D1)


def test_coherence_accepts_boundary_matrices(square):
    f = _flows()["imbalanced"]
    C1 = coherence(f, 0.3, B1=square.B1, B2=square.B2)
    C2 = coherence(f, 0.3,
                   Delta1=hodge_laplacians(square.B1, square.B2)[1])
    assert C1 == pytest.approx(C2)


# ---------------------------------------------------------------------------
# Critical coherence threshold
# ---------------------------------------------------------------------------

def test_critical_threshold_inverts_coherence(square):
    D1 = hodge_laplacians(square.B1, square.B2)[1]
    beta = 0.7
    C_crit = 0.4
    E_c = coherence_threshold_energy(C_crit, beta)
    f = _flows()["alternating"]
    # Scale the flow so its energy sits exactly at the threshold.
    scale = np.sqrt(E_c / edge_energy(f, D1))
    assert coherence(scale * f, beta, Delta1=D1) == pytest.approx(C_crit)


def test_uniform_flow_threshold_is_analytic(square):
    D1 = hodge_laplacians(square.B1, square.B2)[1]
    beta = 0.25
    # Uniform unit flow has E = 8; coherence = exp(-8 beta).
    C = coherence(np.ones(4), beta, Delta1=D1)
    assert C == pytest.approx(np.exp(-8.0 * beta))
    # The coherence crosses C_crit = 0.5 at beta_c = ln 2 / 8.
    beta_c = np.log(2.0) / 8.0
    assert coherence(np.ones(4), beta_c, Delta1=D1) == pytest.approx(0.5)


def test_threshold_rejects_invalid_input():
    with pytest.raises(ValueError):
        coherence_threshold_energy(1.5, 1.0)
    with pytest.raises(ValueError):
        coherence_threshold_energy(0.5, 0.0)


# ---------------------------------------------------------------------------
# Hodge decomposition
# ---------------------------------------------------------------------------

def test_hodge_decomposition_reconstructs_flow(square):
    for name, f in _flows().items():
        dec = hodge_decomposition(f, square.B1, square.B2)
        total = dec["gradient"] + dec["co_gradient"] + dec["harmonic"]
        assert dec["reconstruction_residual"] < 1e-10
        np.testing.assert_allclose(total, f, atol=1e-10)


def test_hodge_components_are_orthogonal(square):
    f = _flows()["imbalanced"]
    dec = hodge_decomposition(f, square.B1, square.B2)
    g, c, h = dec["gradient"], dec["co_gradient"], dec["harmonic"]
    np.testing.assert_allclose(g @ c, 0.0, atol=1e-10)
    np.testing.assert_allclose(g @ h, 0.0, atol=1e-10)
    np.testing.assert_allclose(c @ h, 0.0, atol=1e-10)


def test_harmonic_space_is_trivial_on_square(square):
    # beta1 = 0: every edge flow has zero harmonic component.
    for f in _flows().values():
        dec = hodge_decomposition(f, square.B1, square.B2)
        assert dec["harmonic_norm"] < 1e-10


def test_pure_coboundary_flow_has_zero_coexact_part(square):
    # f = B1.T @ v is a pure gradient flow.
    v = np.array([1.0, -2.0, 0.5, 3.0])
    f = square.B1.T @ v
    dec = hodge_decomposition(f, square.B1, square.B2)
    np.testing.assert_allclose(dec["co_gradient"], 0.0, atol=1e-10)
    np.testing.assert_allclose(dec["harmonic"], 0.0, atol=1e-10)
    np.testing.assert_allclose(dec["gradient"], f, atol=1e-10)


def test_pure_face_flow_has_zero_gradient_part(square):
    # f = B2 @ h is a pure co-gradient flow.
    f = square.B2[:, 0] * 2.5
    dec = hodge_decomposition(f, square.B1, square.B2)
    np.testing.assert_allclose(dec["gradient"], 0.0, atol=1e-10)
    np.testing.assert_allclose(dec["harmonic"], 0.0, atol=1e-10)
    np.testing.assert_allclose(dec["co_gradient"], f, atol=1e-10)


# ---------------------------------------------------------------------------
# Orientation invariance
# ---------------------------------------------------------------------------

def test_orientation_flip_preserves_chain_identity(square):
    for e in range(4):
        B1n, B2n = flip_edge_orientation(square.B1, square.B2, e)
        assert check_chain_identity(B1n, B2n) == 0.0


def test_orientation_flip_preserves_energy(square):
    D1 = hodge_laplacians(square.B1, square.B2)[1]
    f = _flows()["imbalanced"]
    for e in range(4):
        B1n, B2n = flip_edge_orientation(square.B1, square.B2, e)
        fn = transform_cochain_under_flip(f, e)
        D1n = hodge_laplacians(B1n, B2n)[1]
        assert edge_energy(fn, D1n) == pytest.approx(edge_energy(f, D1))
        # Coherence identical as well.
        assert coherence(fn, 0.4, Delta1=D1n) == \
            pytest.approx(coherence(f, 0.4, Delta1=D1))


def test_orientation_flip_spectrum_is_unity_equivalent(square):
    # Reversing edge e conjugates Delta1 by a diagonal sign matrix, so the
    # spectrum is identical.
    rep0 = spectral_analysis(square.B1, square.B2)
    for e in range(4):
        B1n, B2n = flip_edge_orientation(square.B1, square.B2, e)
        repn = spectral_analysis(B1n, B2n)
        np.testing.assert_allclose(repn.eigenvalues["Delta1"],
                                   rep0.eigenvalues["Delta1"], atol=1e-10)


# ---------------------------------------------------------------------------
# Larger complexes / benchmark interface
# ---------------------------------------------------------------------------

def test_grid_complex_is_a_valid_chain_complex():
    c = square_grid_complex(3, 2)
    assert check_chain_identity(c.B1, c.B2) == 0.0
    # Euler characteristic: V - E + F = 1 for a filled disk.
    chi = c.B1.shape[0] - c.B1.shape[1] + c.B2.shape[1]
    assert chi == 1
    rep = spectral_analysis(c.B1, c.B2)
    assert rep.betti[0] == 1 and rep.betti[1] == 0 and rep.betti[2] == 0


def test_square_is_1x1_grid():
    # The 1x1 grid is isomorphic to the square but uses a different edge
    # ordering, so compare invariants rather than raw matrices.
    c = square_grid_complex(1, 1)
    sq = square_complex()
    assert c.B1.shape == sq.B1.shape and c.B2.shape == sq.B2.shape
    assert check_chain_identity(c.B1, c.B2) == 0.0
    rep = spectral_analysis(c.B1, c.B2)
    assert rep.betti == (1, 0, 0)
    np.testing.assert_allclose(rep.eigenvalues["Delta1"],
                               spectral_analysis(sq.B1, sq.B2)
                               .eigenvalues["Delta1"], atol=1e-10)


def test_benchmark_interface_runs():
    out = benchmark_complex(2, 2)
    assert out["counts"] == {"vertices": 9, "edges": 12, "faces": 4}
    assert out["chain_identity_residual"] == 0.0
    assert out["betti"] == (1, 0, 0)
    assert len(out["edge_spectrum"]) == 12
    assert out["laplacian_time_s"] >= 0.0


def test_grid_edge_energy_and_decomposition_consistency():
    c = square_grid_complex(2, 1)
    D1 = hodge_laplacians(c.B1, c.B2)[1]
    rng = np.random.default_rng(0)
    f = rng.normal(size=c.B1.shape[1])
    E = edge_energy(f, D1)
    assert E > 0
    dec = hodge_decomposition(f, c.B1, c.B2)
    np.testing.assert_allclose(
        dec["gradient"] + dec["co_gradient"] + dec["harmonic"], f,
        atol=1e-9)


# ---------------------------------------------------------------------------
# v0.2: unfilled square fixture and the beta1 = 1 -> 0 transition
# ---------------------------------------------------------------------------

@pytest.fixture(scope="module")
def unfilled():
    return unfilled_square_complex()


def test_unfilled_square_has_empty_face_space(unfilled):
    assert unfilled.B2.shape == (4, 0)
    assert unfilled.faces == ()
    # The chain identity holds trivially with no 2-cells.
    assert check_chain_identity(unfilled.B1, unfilled.B2) == 0.0


def test_unfilled_square_betti_is_one_one_zero(unfilled):
    rep = spectral_analysis(unfilled.B1, unfilled.B2)
    assert rep.betti == (1, 1, 0)
    # Delta1 keeps a single zero mode: the perimeter harmonic cycle.
    w = rep.eigenvalues["Delta1"]
    assert np.sum(w <= 1e-10) == 1


def test_filling_the_square_kills_beta1(square, unfilled):
    """Adding the 2-cell changes beta1 from 1 to 0."""
    assert spectral_analysis(unfilled.B1, unfilled.B2).betti[1] == 1
    assert spectral_analysis(square.B1, square.B2).betti[1] == 0


def test_perimeter_flow_is_harmonic_when_unfilled(unfilled):
    f = np.ones(4)  # the perimeter cycle
    dec = hodge_decomposition(f, unfilled.B1, unfilled.B2)
    np.testing.assert_allclose(dec["harmonic"], f, atol=1e-10)
    assert dec["harmonic_norm"] > 0.5
    assert np.linalg.norm(dec["gradient"]) < 1e-10
    assert np.linalg.norm(dec["co_gradient"]) < 1e-10


def test_same_flow_loses_harmonic_part_when_filled(square, unfilled):
    f = np.ones(4)
    dec_open = hodge_decomposition(f, unfilled.B1, unfilled.B2)
    dec_closed = hodge_decomposition(f, square.B1, square.B2)
    # After filling, the cycle becomes a face boundary (co-gradient part).
    assert dec_open["harmonic_norm"] > 0.5
    assert dec_closed["harmonic_norm"] < 1e-10
    assert np.linalg.norm(dec_closed["co_gradient"]) > 0.5


# ---------------------------------------------------------------------------
# v0.2: orientation covariance for both filled and unfilled complexes
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("complex_builder", [square_complex,
                                              unfilled_square_complex])
def test_orientation_covariance_energy(complex_builder):
    c = complex_builder()
    D1 = hodge_laplacians(c.B1, c.B2)[1]
    f = np.array([1.0, -0.5, 0.25, 2.0])
    for e in range(c.B1.shape[1]):
        B1n, B2n = flip_edge_orientation(c.B1, c.B2, e)
        fn = transform_cochain_under_flip(f, e)
        D1n = hodge_laplacians(B1n, B2n)[1]
        assert edge_energy(fn, D1n) == pytest.approx(edge_energy(f, D1))
        assert coherence(fn, 0.3, Delta1=D1n) == \
            pytest.approx(coherence(f, 0.3, Delta1=D1))


def test_orientation_covariance_betti(unfilled):
    rep0 = spectral_analysis(unfilled.B1, unfilled.B2)
    for e in range(4):
        B1n, B2n = flip_edge_orientation(unfilled.B1, unfilled.B2, e)
        repn = spectral_analysis(B1n, B2n)
        assert repn.betti == rep0.betti == (1, 1, 0)


# ---------------------------------------------------------------------------
# v0.2: grid tests over several rectangular sizes
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("nx,ny", [(1, 1), (2, 1), (1, 3), (2, 2),
                                   (3, 2), (4, 3)])
def test_grid_chain_identity_and_euler(nx, ny):
    c = square_grid_complex(nx, ny)
    assert check_chain_identity(c.B1, c.B2) == 0.0
    chi = c.B1.shape[0] - c.B1.shape[1] + c.B2.shape[1]
    assert chi == 1  # filled rectangular grid is a topological disk


@pytest.mark.parametrize("nx,ny", [(1, 1), (2, 1), (1, 3), (2, 2),
                                   (3, 2), (4, 3)])
def test_grid_betti_is_disk(nx, ny):
    c = square_grid_complex(nx, ny)
    rep = spectral_analysis(c.B1, c.B2)
    assert rep.betti == (1, 0, 0)


# ---------------------------------------------------------------------------
# v0.2: sparse operator path
# ---------------------------------------------------------------------------

def test_sparse_laplacians_match_dense(square):
    pytest.importorskip("scipy")
    D0s, D1s, D2s = hodge_laplacians_sparse(square.B1, square.B2)
    D0, D1, D2 = hodge_laplacians(square.B1, square.B2)
    for S, D in ((D0s, D0), (D1s, D1), (D2s, D2)):
        np.testing.assert_allclose(S.toarray(), D, atol=1e-12)


def test_sparse_energy_matches_dense(square):
    pytest.importorskip("scipy")
    _, D1s, _ = hodge_laplacians_sparse(square.B1, square.B2)
    D1 = hodge_laplacians(square.B1, square.B2)[1]
    f = np.array([1.0, -0.5, 0.25, 2.0])
    assert edge_energy_sparse(f, D1s) == pytest.approx(edge_energy(f, D1))


def test_betti_sparse_matches_dense_on_grids():
    pytest.importorskip("scipy")
    for nx, ny in [(1, 1), (2, 2), (3, 2)]:
        c = square_grid_complex(nx, ny)
        out = betti_sparse(c.B1, c.B2)
        rep = spectral_analysis(c.B1, c.B2)
        assert out["betti"] == rep.betti
        assert out["truncated"]["Delta1"] is False
        assert out["truncated"]["Delta2"] is False


def test_betti_sparse_unfilled_square(unfilled):
    pytest.importorskip("scipy")
    out = betti_sparse(unfilled.B1, unfilled.B2)
    assert out["betti"] == (1, 1, 0)


# ---------------------------------------------------------------------------
# v0.2: invalid input and zero-flow behaviour
# ---------------------------------------------------------------------------

def test_validate_boundary_matrices_accepts_valid(square, unfilled):
    validate_boundary_matrices(square.B1, square.B2)
    validate_boundary_matrices(unfilled.B1, unfilled.B2)


def test_validate_boundary_matrices_rejects_bad_chain_identity(square):
    B2_bad = square.B2.copy()
    B2_bad[0, 0] = 2.0  # face boundary no longer closes
    with pytest.raises(ValueError, match="chain identity"):
        validate_boundary_matrices(square.B1, B2_bad)


def test_validate_boundary_matrices_rejects_shape_mismatch(square):
    with pytest.raises(ValueError, match="B1 columns must equal B2 rows"):
        validate_boundary_matrices(square.B1, square.B2[:-1])
    with pytest.raises(ValueError, match="two-dimensional"):
        validate_boundary_matrices(square.B1.ravel(), square.B2)


def test_edge_energy_rejects_wrong_flow_length(square):
    D1 = hodge_laplacians(square.B1, square.B2)[1]
    with pytest.raises(ValueError, match="incompatible"):
        edge_energy(np.ones(3), D1)
    with pytest.raises(ValueError, match="incompatible"):
        edge_energy(np.ones((4, 1)), D1)


def test_zero_flow_behaviour(square, unfilled):
    pytest.importorskip("scipy")
    for c in (square, unfilled):
        D1 = hodge_laplacians(c.B1, c.B2)[1]
        z = np.zeros(c.B1.shape[1])
        assert edge_energy(z, D1) == 0.0
        assert edge_energy_sparse(z, hodge_laplacians_sparse(c.B1, c.B2)[1]) \
            == 0.0
        assert coherence(z, 1.0, Delta1=D1) == pytest.approx(1.0)
        dec = hodge_decomposition(z, c.B1, c.B2)
        assert dec["harmonic_norm"] < 1e-12
        np.testing.assert_allclose(
            dec["gradient"] + dec["co_gradient"] + dec["harmonic"], z,
            atol=1e-12)


def test_coherence_rejects_missing_operators(square):
    with pytest.raises(ValueError, match="provide Delta1"):
        coherence(np.ones(4), 0.5)
# Adversarial validation and independent harmonic projection
# ---------------------------------------------------------------------------

def test_hodge_rejects_broken_chain_identity(square):
    B2_bad = square.B2.copy()
    B2_bad[0, 0] *= -1.0
    with pytest.raises(ValueError, match="chain identity"):
        hodge_laplacians(square.B1, B2_bad)
    with pytest.raises(ValueError, match="chain identity"):
        hodge_decomposition(np.ones(4), square.B1, B2_bad)


def test_hodge_rejects_nonfinite_inputs(square):
    B1_bad = square.B1.copy()
    B1_bad[0, 0] = np.nan
    with pytest.raises(ValueError, match="finite"):
        hodge_laplacians(B1_bad, square.B2)
    with pytest.raises(ValueError, match="finite"):
        hodge_decomposition([1.0, np.inf, 0.0, 0.0],
                            square.B1, square.B2)


def test_hodge_rejects_wrong_cochain_shape(square):
    with pytest.raises(ValueError, match="one-dimensional"):
        hodge_decomposition([[1.0, 0.0, 0.0, 0.0]],
                            square.B1, square.B2)
    with pytest.raises(ValueError, match="one value per edge"):
        hodge_decomposition([1.0, 0.0], square.B1, square.B2)


def test_unfilled_square_cycle_is_independently_harmonic(square):
    B2_empty = np.zeros((square.B1.shape[1], 0))
    f = np.ones(square.B1.shape[1])
    dec = hodge_decomposition(f, square.B1, B2_empty)
    assert dec["harmonic_norm"] == pytest.approx(2.0)
    assert dec["harmonic_laplacian_residual"] < 1e-10
    assert dec["reconstruction_residual"] < 1e-10
    assert dec["orthogonality_residuals"]["gradient_harmonic"] == pytest.approx(0.0)
    assert dec["orthogonality_residuals"]["co_gradient_harmonic"] == pytest.approx(0.0)


def test_filled_square_has_independently_zero_harmonic_component(square):
    dec = hodge_decomposition(np.array([2.5, 0.2, 1.5, 0.1]),
                              square.B1, square.B2)
    assert dec["harmonic_norm"] < 1e-10
    assert dec["harmonic_laplacian_residual"] < 1e-10
    assert max(abs(v) for v in dec["orthogonality_residuals"].values()) < 1e-10
# Independent harmonic-cycle falsification controls
# --------------------------------------------------------------------------------------

def test_unfilled_square_cycle_is_harmonic():
    sq = square_complex()
    B2_unfilled = np.zeros((sq.B1.shape[1], 0), dtype=float)
    f = np.ones(sq.B1.shape[1], dtype=float)
    dec = hodge_decomposition(f, sq.B1, B2_unfilled)
    np.testing.assert_allclose(dec["gradient"], 0.0, atol=1e-10)
    np.testing.assert_allclose(dec["co_gradient"], 0.0, atol=1e-10)
    np.testing.assert_allclose(dec["harmonic"], f, atol=1e-10)
    assert dec["harmonic_validated"] is True
    assert dec["harmonic_boundary_norm"] < 1e-10
    assert dec["harmonic_coboundary_norm"] == 0.0
    assert dec["harmonic_norm"] == pytest.approx(2.0)


def test_filling_square_moves_cycle_out_of_harmonic_kernel(square):
    f = np.ones(4, dtype=float)
    unfilled = hodge_decomposition(f, square.B1, np.zeros((4, 0)))
    filled = hodge_decomposition(f, square.B1, square.B2)
    assert unfilled["harmonic_norm"] == pytest.approx(2.0)
    assert filled["harmonic_norm"] < 1e-10
    assert filled["co_gradient"] == pytest.approx(f)
    assert filled["harmonic_validated"] is True


def test_harmonic_energy_blind_spot_is_explicit(square):
    from models.qc_chain_hodge import hodge_energy_components
    f = np.ones(4, dtype=float)
    unfilled = hodge_energy_components(f, square.B1, np.zeros((4, 0)))
    assert unfilled["harmonic_norm"] == pytest.approx(2.0)
    assert unfilled["harmonic_energy"] == 0.0
    assert unfilled["total_energy"] == pytest.approx(0.0)
    assert unfilled["energy_identity_residual"] < 1e-10


def test_harmonic_certificate_rejects_invalid_chain(square):
    bad_B2 = square.B2.copy()
    bad_B2[0, 0] *= -1.0
    with pytest.raises(ValueError, match="invalid chain complex"):
        hodge_decomposition(np.ones(4), square.B1, bad_B2)


def test_hodge_decomposition_rejects_wrong_flow_shape(square):
    with pytest.raises(ValueError, match="one-dimensional edge cochain"):
        hodge_decomposition(np.ones(3), square.B1, square.B2)


def test_hodge_decomposition_rejects_nonfinite_flow(square):
    f = np.ones(4)
    f[0] = np.nan
    with pytest.raises(ValueError, match="finite values"):
        hodge_decomposition(f, square.B1, square.B2)


def test_hodge_energy_components_matches_direct_quadratic(square):
    from models.qc_chain_hodge import hodge_energy_components
    f = np.array([2.0, 0.5, 1.0, -0.5])
    out = hodge_energy_components(f, square.B1, square.B2)
    assert out["gradient_energy"] == pytest.approx(5.5)
    assert out["coexact_energy"] == pytest.approx(4.5)
    assert out["harmonic_energy"] == 0.0
    assert out["total_energy"] == pytest.approx(10.0)
    assert out["direct_energy"] == pytest.approx(10.0)
    assert out["energy_identity_residual"] < 1e-10
    assert out["harmonic_validated"] is True
