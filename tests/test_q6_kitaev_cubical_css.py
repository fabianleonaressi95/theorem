import importlib.util
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "audit_q6_kitaev_cubical_css.py"
spec = importlib.util.spec_from_file_location("q6_kitaev_css", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def test_q6_cubical_cell_counts_and_boundary_ranks():
    result = module.audit(6)
    assert result["cell_counts"] == {"0": 64, "1": 192, "2": 240, "3": 160, "4": 60, "5": 12, "6": 1}
    assert result["boundary_ranks"] == {"1": 63, "2": 129, "3": 111, "4": 49, "5": 11, "6": 1}

def test_chain_complex_identities_hold_over_f2():
    cells = module.cubical_cells(6)
    assert all(module.chain_identity_holds(cells, k) for k in range(1, 6))

def test_kitaev_edge_qubit_css_code_has_no_logical_qubits():
    result = module.audit(6)
    assert result["edge_qubit_kitaev_css"]["encoded_qubits"] == 0
    assert result["homology"]["H1_of_two_skeleton"] == 0

def test_face_qubit_dual_css_code_has_no_logical_qubits_on_full_three_skeleton():
    result = module.audit(6)
    assert result["homology"]["H2_of_two_skeleton"] == 111
    assert result["homology"]["H2_after_3_cells_are_attached"] == 0
    assert result["face_qubit_dual_css"]["encoded_qubits"] == 0

def test_audit_is_an_exact_certificate():
    assert module.audit(6)["status"] == "EXACT_CERTIFICATE"
