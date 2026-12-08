import numpy as np
import pytest

from src.q6_quasicrystal_controls import (
    CONDITIONS,
    build_four_way_q6_controls,
    spectral_summary,
)


@pytest.fixture(scope="module")
def four_way():
    return build_four_way_q6_controls(
        radii=(1.5, 2.0),
        window_radius=1.0,
        integer_bound=4,
        lateral_weight=0.15,
        scale_weight=0.10,
    )


def test_four_conditions_share_fibre_and_vertex_counts(four_way):
    assert tuple(four_way["models"]) == CONDITIONS
    assert four_way["n_cells_by_level"] == (9, 17)
    assert four_way["n_cells"] == 26
    assert four_way["n_vertices"] == 26 * 64
    for model in four_way["models"].values():
        assert model["n_cells"] == 26
        assert model["n_vertices"] == 1664


def test_four_conditions_match_lateral_weight_budget(four_way):
    assert four_way["matching"]["same_lateral_weight_budget_per_level"]
    budgets = [
        model["lateral_weight_budget_by_level"]
        for model in four_way["models"].values()
    ]
    assert all(np.allclose(budgets[0], b) for b in budgets[1:])


def test_hierarchy_and_quasiperiodicity_are_orthogonal_switches(four_way):
    models = four_way["models"]
    assert not models["periodic"]["hierarchy_enabled"]
    assert not models["periodic"]["quasiperiodic_support"]
    assert models["hierarchical"]["hierarchy_enabled"]
    assert not models["hierarchical"]["quasiperiodic_support"]
    assert not models["quasiperiodic"]["hierarchy_enabled"]
    assert models["quasiperiodic"]["quasiperiodic_support"]
    assert models["hierarchical_quasiperiodic"]["hierarchy_enabled"]
    assert models["hierarchical_quasiperiodic"]["quasiperiodic_support"]


def test_all_control_laplacians_are_symmetric_psd_and_have_constant_null_mode(
    four_way,
):
    rng = np.random.default_rng(20261208)
    for model in four_way["models"].values():
        L = model["laplacian"]
        ones = np.ones(model["n_vertices"])
        assert (L - L.T).nnz == 0
        assert np.max(np.abs(L @ ones)) < 1e-10
        x = rng.normal(size=model["n_vertices"])
        assert float(x @ (L @ x)) >= -1e-8


def test_periodic_and_quasiperiodic_edge_supports_are_distinct(four_way):
    periodic = four_way["models"]["periodic"]
    quasi = four_way["models"]["quasiperiodic"]
    assert periodic["n_edges"] != quasi["n_edges"]
    assert "periodic_lateral" in periodic["edge_types"]
    assert "quasiperiodic_lateral" in quasi["edge_types"]


def test_spectral_summary_is_explicitly_partial(four_way):
    summary = spectral_summary(four_way["models"]["periodic"], k=4)
    assert summary["requested_eigenvalues"] == 4
    assert summary["full_spectrum_computed"] is False
    assert len(summary["returned_eigenvalues"]) <= 4


def test_spectral_summary_rejects_invalid_k(four_way):
    with pytest.raises(ValueError):
        spectral_summary(four_way["models"]["periodic"], k=1)
