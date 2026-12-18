import importlib.util
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "audit_q6_kitaev_relative_boundary_code.py"
spec = importlib.util.spec_from_file_location("q6_relative_css", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def test_relative_cell_counts_and_boundary_ranks():
    result = module.audit(6)
    assert result["relative_cell_counts"] == {"0": 32, "1": 128, "2": 192, "3": 144, "4": 58, "5": 12, "6": 1}
    assert result["relative_boundary_ranks"] == {"1": 32, "2": 95, "3": 97, "4": 47, "5": 11, "6": 1}

def test_relative_chain_complex_squares_to_zero():
    cells = module.relative_cells(6)
    assert all(module.chain_identity_holds(cells, k) for k in range(1, 6))

def test_css_dimension_is_one_logical_qubit():
    result = module.audit(6)
    assert result["css_code"]["n"] == 128
    assert result["css_code"]["k"] == 1

def test_logical_distances_are_two_and_thirty_two():
    result = module.audit(6)
    assert result["css_code"]["d_X"] == 2
    assert result["css_code"]["d_Z"] == 32
    assert result["css_code"]["parameters"] == "[[128,1,2]]"

def test_exact_certificate_status():
    assert module.audit(6)["status"] == "EXACT_CERTIFICATE"
