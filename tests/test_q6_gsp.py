import numpy as np
import pytest

from src.q6_gsp import (
    degree_preserving_rewire,
    exact_q6_spectrum,
    graph_laplacian,
    heat_diffusion,
    q6_adjacency,
    run_q6_gsp_benchmark,
)
from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex


def test_q6_graph_has_canonical_dimensions_and_degree():
    c = build_q6_cochain_complex()
    A = q6_adjacency(c)
    assert A.shape == (64, 64)
    assert np.count_nonzero(np.triu(A, 1)) == 192
    assert np.array_equal(A.sum(axis=1), np.full(64, 6))
    assert np.array_equal(A, A.T)
    assert np.all(np.diag(A) == 0)


def test_q6_laplacian_matches_exact_binomial_spectrum():
    L = graph_laplacian(q6_adjacency())
    observed = np.linalg.eigvalsh(L)
    assert np.allclose(observed, exact_q6_spectrum(), atol=1e-10)
    assert np.array_equal(exact_q6_spectrum(),
                          np.repeat(2 * np.arange(7),
                                    [1, 6, 15, 20, 15, 6, 1]))


def test_heat_diffusion_conserves_mass_and_dissipates_energy():
    A = q6_adjacency()
    rng = np.random.default_rng(20261208)
    x = rng.normal(size=64)
    result = heat_diffusion(A, x, times=[0.0, 0.01, 0.1, 0.5, 1.0])
    assert np.max(np.abs(result["mass_drift"])) < 1e-10
    assert result["energy_monotone"]
    assert np.all(np.diff(result["energy"]) <= 1e-10)
    assert result["energy"][-1] < result["energy"][0]


def test_constant_signal_is_fixed_by_heat_semigroup():
    x = np.full(64, 3.25)
    result = heat_diffusion(q6_adjacency(), x, times=[0.0, 0.2, 1.0])
    assert np.allclose(result["states"], x[None, :], atol=1e-12)


def test_degree_preserving_rewire_is_connected_and_reproducible():
    A = q6_adjacency()
    r1 = degree_preserving_rewire(A, seed=77, accepted_switches=200)
    r2 = degree_preserving_rewire(A, seed=77, accepted_switches=200)
    assert r1["accepted_switches"] == 200
    assert r1["connected"]
    assert np.array_equal(r1["adjacency"], r2["adjacency"])
    assert np.array_equal(r1["adjacency"].sum(axis=1), np.full(64, 6))
    assert np.array_equal(r1["adjacency"], r1["adjacency"].T)
    assert np.count_nonzero(np.triu(r1["adjacency"], 1)) == 192


def test_benchmark_is_reproducible_and_audited():
    a = run_q6_gsp_benchmark(seed=314, n_null=2, accepted_switches=120)
    b = run_q6_gsp_benchmark(seed=314, n_null=2, accepted_switches=120)
    assert a["audit"]["spectrum_matches_exact"]
    assert a["audit"]["degree_six"]
    assert a["audit"]["connected"]
    assert a["audit"]["heat_energy_monotone"]
    assert a["audit"]["heat_mass_conserved"]
    assert a["q6"] == b["q6"]
    assert a["null_model_summary"] == b["null_model_summary"]


@pytest.mark.parametrize("bad_times", [[-1.0], [], [np.nan]])
def test_heat_diffusion_rejects_invalid_times(bad_times):
    with pytest.raises(ValueError):
        heat_diffusion(q6_adjacency(), np.ones(64), times=bad_times)


def test_laplacian_rejects_asymmetric_adjacency():
    A = q6_adjacency()
    A[0, 1] = 0
    with pytest.raises(ValueError):
        graph_laplacian(A)
