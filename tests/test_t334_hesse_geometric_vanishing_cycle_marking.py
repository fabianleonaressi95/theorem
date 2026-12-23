import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "t334_hesse_geometric_vanishing_cycle_marking.py"
SPEC = importlib.util.spec_from_file_location("t334_hesse_geometric_vanishing_cycle_marking", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_source_slopes_are_primitive_and_distinct_mod_three():
    result = MODULE.audit()
    assert result["primitive_slopes"] is True
    assert result["four_distinct_P1_F3_classes"] is True


def test_each_local_monodromy_is_gamma_three_parabolic():
    result = MODULE.audit()
    assert result["all_local_checks"] is True
    assert result["local_monodromies"] == [
        [[1, 0], [-3, 1]],
        [[1, 3], [0, 1]],
        [[-2, 3], [-3, 4]],
        [[4, 3], [-3, -2]],
    ]


def test_geometric_slope_order_has_exact_identity_product():
    result = MODULE.audit()
    assert result["ordered_labels"] == [1, 3, 2, 4]
    assert result["ordered_product"] == [[1, 0], [0, 1]]
    assert result["product_is_identity"] is True
