import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"scripts/audits/geom_naressi_37_b7_half_loop_symmetry.py"
OUT=ROOT/"audits/GEOM_NARESSI_37_B7_HALF_LOOP_SYMMETRY.json"

def test_b7_cell_only_half_turn_is_rejected_as_operator_symmetry():
    subprocess.run([sys.executable,str(SCRIPT)],cwd=ROOT,check=True)
    d=json.loads(OUT.read_text(encoding="utf-8"))
    # The signed cellular permutation is an exact orthogonal involution.
    assert d["S_square_error"]<1e-12
    assert d["S_orthogonality_error"]<1e-12
    # But its lift acting trivially on each local R^2 fibre is NOT a
    # symmetry of the supplied BGTD-Cartan operator family.
    assert d["H(theta+pi)=S H(theta) S^T maximum_frobenius_defect"]>100.0
    assert d["S_kernel_to_endpoint_projector_residual"]>1.0
    assert d["induced_matrix_orthogonality_error"]>1.0
    assert d["induced_matrix_involution_error"]>1.0
    assert d["plus_eigenspace_rank_if_involution"] is None
    assert d["minus_eigenspace_rank_if_involution"] is None
