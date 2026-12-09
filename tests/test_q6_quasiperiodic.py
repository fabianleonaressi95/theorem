import numpy as np
import pytest

from src.q6_quasiperiodic import (
    build_hierarchical_quasiperiodic_q6,
    octagonal_cut_project_patch,
)


def test_octagonal_cut_project_patch_is_deterministic_and_has_unit_step_edges():
    a = octagonal_cut_project_patch(radius=2.0, window_radius=1.0,
                                    integer_bound=4)
    b = octagonal_cut_project_patch(radius=2.0, window_radius=1.0,
                                    integer_bound=4)
    assert a["integer_labels"] == b["integer_labels"]
    assert np.array_equal(a["physical_coordinates"], b["physical_coordinates"])
    assert len(a["integer_labels"]) == 17
    for i, j, axis in a["site_edges"]:
        delta = np.asarray(a["integer_labels"][j]) - np.asarray(a["integer_labels"][i])
        expected = np.zeros(4, dtype=int)
        expected[axis] = 1
        assert np.array_equal(delta, expected)


def test_hierarchical_q6_lift_has_nested_levels_and_three_edge_types():
    result = build_hierarchical_quasiperiodic_q6(
        radii=(1.5, 2.0), window_radius=1.0, integer_bound=4
    )
    assert result["n_cells_by_level"] == (9, 17)
    assert result["n_cells"] == 26
    assert result["n_vertices"] == 26 * 64
    assert result["q6_fibre_edges_per_cell"] == 192
    assert result["laplacian"].shape == (result["n_vertices"],) * 2
    assert set(result["edge_types"]) == {
        "q6_fibre", "quasiperiodic_lateral", "inter_scale"
    }
    assert len(result["edges"]) == len(result["weights"])
    assert len({tuple(e) for e in result["edges"].tolist()}) == len(result["edges"])


def test_weighted_laplacian_is_symmetric_psd_and_annihilates_constants():
    result = build_hierarchical_quasiperiodic_q6(
        radii=(1.5, 2.0), window_radius=1.0, integer_bound=4
    )
    L = result["laplacian"]
    ones = np.ones(result["n_vertices"])
    assert np.max(np.abs(L @ ones)) < 1e-12
    assert (L - L.T).nnz == 0
    rng = np.random.default_rng(20261208)
    x = rng.normal(size=result["n_vertices"])
    assert float(x @ (L @ x)) >= -1e-9


@pytest.mark.parametrize("radii", [(), (2.0, 2.0), (3.0, 2.0)])
def test_invalid_scale_sequences_are_rejected(radii):
    with pytest.raises(ValueError):
        build_hierarchical_quasiperiodic_q6(radii=radii)


def test_cut_project_patch_rejects_truncated_integer_search():
    with pytest.raises(ValueError, match="integer_bound truncates"):
        octagonal_cut_project_patch(radius=4.0, window_radius=1.0,
                                    integer_bound=1)
