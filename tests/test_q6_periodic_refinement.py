import numpy as np
import pytest

from src.q6_periodic_refinement import (
    audit_periodic_refinement,
    build_periodic_cubical_3d,
    periodic_bloch_dispersion,
    periodic_gauss_residual,
    periodic_gauge_transform,
    periodic_maxwell_fields,
)


def test_periodic_incidence_is_a_cochain_complex_and_hodge_weights_are_positive():
    d = build_periodic_cubical_3d(4, length=2.0)
    assert d["dims"] == {"C0": 64, "C1": 192, "C2": 192}
    assert (d["D1"] @ d["D0"]).nnz == 0
    assert np.all(d["star1"] == pytest.approx(0.5))
    assert np.all(d["star2"] == pytest.approx(2.0))
    assert np.all(d["star1"] > 0)
    assert np.all(d["star2"] > 0)


def test_time_dependent_gauge_invariance_on_periodic_complex():
    d = build_periodic_cubical_3d(3)
    rng = np.random.default_rng(20261204)
    ne, nv = d["D0"].shape
    A, Adot = rng.normal(size=ne), rng.normal(size=ne)
    varphi, lam, lam_dot = (rng.normal(size=nv) for _ in range(3))
    transformed = periodic_gauge_transform(A, Adot, varphi, lam, lam_dot, d)
    f0 = periodic_maxwell_fields(A, Adot, varphi, d)
    f1 = periodic_maxwell_fields(
        transformed["A"], transformed["Adot"], transformed["varphi"], d
    )
    assert np.allclose(f0["E"], f1["E"], atol=1e-12)
    assert np.allclose(f0["B"], f1["B"], atol=1e-12)


def test_gauss_constraint_on_projected_transverse_electric_field():
    d = build_periodic_cubical_3d(3)
    rng = np.random.default_rng(31)
    raw = rng.normal(size=d["D0"].shape[0])
    # Project in the star1 inner product onto ker(D0.T star1).
    D0 = d["D0"].astype(float)
    W = d["star1"]
    lap = (D0.T @ D0).toarray()
    rhs = np.asarray(D0.T @ (W * raw)).ravel()
    potential = np.linalg.pinv(lap) @ rhs
    E = raw - D0 @ potential
    assert np.linalg.norm(periodic_gauss_residual(E, d)) < 1e-9


def test_bloch_transverse_modes_match_sparse_incidence_operator():
    n, length = 4, 1.0
    d = build_periodic_cubical_3d(n, length)
    mode = (1, 0, 0)
    # A_y(v)=exp(i k_x x_v), A_x=A_z=0 is a transverse Bloch mode.
    A = np.zeros(d["D0"].shape[0], dtype=complex)
    for edge_id, (v, axis) in enumerate(d["edges"]):
        if axis == 1:
            A[edge_id] = np.exp(2j * np.pi * mode[0] * v[0] / n)
    B = d["D1"] @ A
    K_A = d["D1"].T @ (d["star2"] * B)
    result = periodic_bloch_dispersion(mode, n, length)
    residual = K_A - result["omega_squared"][1] * (d["star1"] * A)
    assert np.linalg.norm(residual) < 1e-10
    assert result["transverse_degeneracy"] == 2


def test_equal_wave_number_directions_become_isotropic_under_refinement():
    report = audit_periodic_refinement((12, 24, 48))
    assert all(report["checks"].values()), report
    spreads = [x["relative_directional_spread"] for x in report["low_k_isotropy"]]
    assert spreads[0] > spreads[1] > spreads[2]
    speeds = [x["mean_phase_speed"] for x in report["low_k_isotropy"]]
    assert abs(speeds[-1] - 1.0) < abs(speeds[0] - 1.0)


def test_invalid_periodic_grid_is_rejected():
    with pytest.raises(ValueError):
        build_periodic_cubical_3d(2)
