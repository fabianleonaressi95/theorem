import numpy as np
import pytest

from src.q6_sheaf_gauge import (
    assemble_q6_covariant_d0_oriented,
    gauge_transform_cochain,
    gauge_transform_sheaf,
)
from src.q6_sheaf_mpnn_local import (
    apply_q6_sheaf_laplacian_local,
    assemble_q6_covariant_d0,
)
from src.q6_sheaf_vision import Q6BinocularSheaf, q6_edges


def _orthogonal_choices():
    return (
        np.array([[1.0, 0.0], [0.0, 1.0]]),
        np.array([[0.0, 1.0], [1.0, 0.0]]),
        np.array([[-1.0, 0.0], [0.0, 1.0]]),
        np.array([[0.0, -1.0], [1.0, 0.0]]),
    )


def _signed_permutation_sheaf():
    choices = _orthogonal_choices()
    links = {
        (u, v): tuple(tuple(float(z) for z in row)
                      for row in choices[(axis + u + v) % len(choices)])
        for u, v, axis in q6_edges()
    }
    return Q6BinocularSheaf(links)


def _signed_permutation_gauges():
    choices = _orthogonal_choices()
    return {v: choices[(3 * v + v // 4) % len(choices)] for v in range(64)}


def test_vertex_gauge_covariance_of_coboundary_energy_and_laplacian():
    sheaf = _signed_permutation_sheaf()
    gauges = _signed_permutation_gauges()
    rng = np.random.default_rng(35401)
    x = rng.integers(-4, 5, size=(64, 2)).astype(float)

    transformed_sheaf = gauge_transform_sheaf(sheaf, gauges)
    transformed_x = gauge_transform_cochain(x, gauges)

    old_coboundary = np.asarray(sheaf.coboundary(x.tolist()))
    new_coboundary = np.asarray(transformed_sheaf.coboundary(transformed_x.tolist()))
    expected_coboundary = np.stack([
        gauges[v] @ old_coboundary[i]
        for i, (u, v, _axis) in enumerate(q6_edges())
    ])
    assert np.array_equal(new_coboundary, expected_coboundary)

    assert sheaf.energy(x.tolist()) == transformed_sheaf.energy(transformed_x.tolist())

    old_laplacian = apply_q6_sheaf_laplacian_local(x, sheaf)
    new_laplacian = apply_q6_sheaf_laplacian_local(transformed_x, transformed_sheaf)
    expected_laplacian = gauge_transform_cochain(old_laplacian, gauges)
    assert np.array_equal(new_laplacian, expected_laplacian)


def test_orientation_reversal_preserves_edge_energy_and_laplacian():
    sheaf = _signed_permutation_sheaf()
    canonical = assemble_q6_covariant_d0(sheaf, rank=2)
    all_edges = {(u, v) for u, v, _axis in q6_edges()}
    selected = {(u, v) for i, (u, v, _axis) in enumerate(q6_edges()) if i % 3 == 0}
    rng = np.random.default_rng(35402)
    x = rng.integers(-3, 4, size=128).astype(float)

    for reversed_edges in (set(), selected, all_edges):
        oriented = assemble_q6_covariant_d0_oriented(
            sheaf, rank=2, reversed_edges=reversed_edges
        )
        assert np.array_equal(oriented.T @ oriented, canonical.T @ canonical)
        assert np.array_equal(
            oriented.T @ (oriented @ x),
            canonical.T @ (canonical @ x),
        )


def test_flattened_gauge_transform_and_invalid_gauge_rejection():
    gauges = _signed_permutation_gauges()
    x = np.arange(128, dtype=float)
    transformed = gauge_transform_cochain(x, gauges)
    assert transformed.shape == (128,)
    assert np.array_equal(
        transformed.reshape(64, 2),
        gauge_transform_cochain(x.reshape(64, 2), gauges),
    )

    bad = dict(gauges)
    bad[0] = np.array([[2.0, 0.0], [0.0, 1.0]])
    with pytest.raises(ValueError):
        gauge_transform_cochain(x, bad)
