"""Regression tests for the cell-local matched Palatini F-sector kernel."""
import pytest

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cubical_cartan_2_2_matched_kernel as mk


def test_single_cell_matched_kernel_equals_action_curvature_sector():
    cell = ((0, 1, 2, 3), 0)
    result = mk.identity_gate(
        varied_link=(0, 1),
        X=q.lorentz_sl2_basis()[0],
        cells=(cell,),
    )
    assert result["cells_compared"] == 1
    assert result["residual"] == pytest.approx(0.0, abs=1e-11)
    assert result["matched_pairing"] == pytest.approx(
        result["palatini_curvature_sector"], abs=1e-11
    )
    assert result["total_derivative"] == pytest.approx(
        result["coframe_sector"] + result["palatini_curvature_sector"],
        abs=1e-11,
    )
    assert len(result["cell_contributions"][((0, 1, 2, 3), 0)]["contributions"]) == 6


def test_matched_kernel_preserves_all_selected_cell_contributions():
    cells = (((0, 1, 2, 3), 0), ((0, 1, 2, 4), 0))
    result = mk.identity_gate(
        varied_link=(0, 1),
        X=q.lorentz_sl2_basis()[0],
        cells=cells,
    )
    assert result["cells_compared"] == 2
    assert len(result["cell_contributions"]) == 2
    assert result["residual"] == pytest.approx(0.0, abs=1e-10)
