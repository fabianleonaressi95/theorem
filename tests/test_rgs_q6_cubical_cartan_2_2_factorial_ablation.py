"""Tests for the 16-way Q6 2+2 factorial ablation."""
import pytest

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cubical_cartan_2_2_factorial_ablation as fa


def test_factorial_design_has_sixteen_unique_configurations():
    from itertools import product
    configs = list(product(fa.PLACEMENTS, fa.SAMPLINGS,
                           fa.BIVECTORS, fa.TRANSPORTS))
    assert len(configs) == 16
    assert len(set(configs)) == 16


def test_matched_corner_reproduces_cell_curvature_sector():
    result = fa.matched_corner_identity_gate()
    assert result["pairing"] == pytest.approx(
        result["palatini_curvature_sector"], abs=1e-10)
    assert result["absolute_residual"] <= 1e-10
    assert result["cells_compared"] == 1


def test_each_factorial_configuration_has_same_case_count():
    # Keep this as a small structural check; the full 2,304 evaluations run
    # in the dedicated workflow diagnostic.
    result = fa.evaluate_configuration(
        q.LINKS, q.EDGE_COFRAMES, (0, 1),
        q.lorentz_sl2_basis()[0], (((0, 1, 2, 3), 0),),
        "symmetric", "single", "whitney", "frozen")
    assert result["cells_compared"] == 1
    assert len(result["cell_records"][((0, 1, 2, 3), 0)]["splits"]) == 12
    assert result["absolute_residual"] >= 0.0
