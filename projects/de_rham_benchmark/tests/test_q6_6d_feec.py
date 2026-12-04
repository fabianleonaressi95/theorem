import numpy as np
import pytest

from ddr.feec_mass import (
    assemble_consistent_masses,
    consistent_hodge_matrices,
)
from ddr.geometry import PullbackGeometry
from ddr.hodge import consistent_hodge_energy_operator
from ddr.mesh import CubicalMesh


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, (64, 192, 240)),
        (2, (729, 2916, 4860)),
    ],
)
def test_cubical_mesh_reproduces_q6_grid_complex_counts_and_chain_identity(n, expected):
    mesh = CubicalMesh(n, 6)
    assert tuple(mesh.nk[:3]) == expected
    assert (mesh.dmat[1] @ mesh.dmat[0]).nnz == 0


@pytest.mark.parametrize("n", [1, 2])
def test_full_6d_grid_consistent_feec_masses_are_spd_on_random_vectors(n):
    mesh = CubicalMesh(n, 6)
    geometry = PullbackGeometry(
        mesh, {"type": "identity"}, {"type": "identity"}, nq=2, nqf=2
    )
    masses, diagnostics = assemble_consistent_masses(
        mesh, geometry, max_degree=2
    )

    assert len(masses) == 3
    assert [M.shape[0] for M in masses] == mesh.nk[:3]
    assert [entry["k"] for entry in diagnostics] == [0, 1, 2]
    rng = np.random.default_rng(20261204 + n)
    for M in masses:
        x = rng.standard_normal(M.shape[0])
        assert float(x @ (M @ x)) > 0.0
        assert np.all(M.diagonal() > 0.0)
        assert np.max(np.abs((M - M.T).data), initial=0.0) < 1e-13


def test_matrix_free_consistent_hodge_operator_matches_dense_reference():
    mesh = CubicalMesh(1, 2)
    geometry = PullbackGeometry(
        mesh, {"type": "identity"}, {"type": "identity"}, nq=2, nqf=2
    )
    masses, _ = assemble_consistent_masses(mesh, geometry)
    dense_energy = consistent_hodge_matrices(mesh, masses)[1]
    operator = consistent_hodge_energy_operator(
        mesh.dmat[0], mesh.dmat[1], masses, k=1
    )

    rng = np.random.default_rng(20261205)
    x = rng.standard_normal(mesh.nk[1])
    y = rng.standard_normal(mesh.nk[1])
    assert np.allclose(operator @ x, dense_energy @ x, rtol=1e-12, atol=1e-12)
    assert np.isclose(x @ (operator @ y), y @ (operator @ x), rtol=1e-12, atol=1e-12)


def test_matrix_free_consistent_hodge_operator_on_q6_2_skeleton_of_6d_grid():
    mesh = CubicalMesh(1, 6)
    geometry = PullbackGeometry(
        mesh, {"type": "identity"}, {"type": "identity"}, nq=2, nqf=2
    )
    masses, _ = assemble_consistent_masses(mesh, geometry, max_degree=2)
    operator = consistent_hodge_energy_operator(
        mesh.dmat[0], mesh.dmat[1], masses, k=1
    )

    rng = np.random.default_rng(20261206)
    x = rng.standard_normal(mesh.nk[1])
    y = rng.standard_normal(mesh.nk[1])
    bx = operator @ x
    by = operator @ y
    assert np.all(np.isfinite(bx))
    assert np.isclose(x @ by, y @ bx, rtol=1e-10, atol=1e-10)
    assert x @ bx >= -1e-10
