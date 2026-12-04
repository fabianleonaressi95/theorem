from pathlib import Path
import sys
from types import SimpleNamespace

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_q6_whitney_spectral_refinement import build_q6_whitney_mesh
from ddr.feec_mass import (
    assemble_consistent_masses,
    assemble_q6_surface_masses,
    consistent_hodge_matrices,
)
from ddr.geometry import PullbackGeometry
from ddr.hodge import consistent_hodge_energy_operator
from ddr.mesh import CubicalMesh


@pytest.mark.parametrize("n", [1, 2, 4])
def test_q6_surface_adapter_reproduces_existing_consistent_feec_masses(n):
    q6 = build_q6_whitney_mesh(n)
    masses, diagnostics = assemble_q6_surface_masses(q6)

    assert [M.shape for M in masses] == [
        (len(q6.vertices), len(q6.vertices)),
        (len(q6.edges), len(q6.edges)),
        (len(q6.faces), len(q6.faces)),
    ]
    assert [d["k"] for d in diagnostics] == [0, 1, 2]
    for assembled, reference in zip(masses, (q6.mass0, q6.mass1, q6.mass2)):
        difference = assembled - reference
        assert difference.nnz == 0 or np.max(np.abs(difference.data)) < 1e-14
        assert np.all(assembled.diagonal() > 0)
    assert all(d["max_abs_asymmetry"] < 1e-14 for d in diagnostics)


def test_q6_surface_adapter_respects_reversed_global_edge_orientation():
    q6 = build_q6_whitney_mesh(1)
    edges = list(q6.edges)
    edges[0] = tuple(reversed(edges[0]))
    oriented = SimpleNamespace(
        n=q6.n, vertices=q6.vertices, edges=tuple(edges), faces=q6.faces
    )
    masses, _ = assemble_q6_surface_masses(oriented)

    signs = np.ones(len(edges))
    signs[0] = -1.0
    expected_m1 = q6.mass1.multiply(signs[:, None]).multiply(signs[None, :])
    difference = masses[1] - expected_m1
    assert difference.nnz == 0 or np.max(np.abs(difference.data)) < 1e-14
    assert np.allclose(masses[0].toarray(), q6.mass0.toarray())
    assert np.allclose(masses[2].toarray(), q6.mass2.toarray())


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

    rng = np.random.default_rng(20261204)
    x = rng.standard_normal(mesh.nk[1])
    y = rng.standard_normal(mesh.nk[1])
    assert np.allclose(operator @ x, dense_energy @ x, rtol=1e-12, atol=1e-12)
    assert np.isclose(x @ (operator @ y), y @ (operator @ x), rtol=1e-12, atol=1e-12)


def test_matrix_free_consistent_hodge_operator_runs_on_q6_surface_complex():
    q6 = build_q6_whitney_mesh(1)
    masses, _ = assemble_q6_surface_masses(q6)
    operator = consistent_hodge_energy_operator(q6.d0, q6.d1, masses, k=1)

    rng = np.random.default_rng(20261205)
    x = rng.standard_normal(len(q6.edges))
    y = rng.standard_normal(len(q6.edges))
    bx, by = operator @ x, operator @ y
    assert np.all(np.isfinite(bx))
    assert np.isclose(x @ by, y @ bx, rtol=1e-11, atol=1e-11)
    assert x @ bx >= -1e-10
