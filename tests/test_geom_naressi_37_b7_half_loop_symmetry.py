import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"scripts/audits/geom_naressi_37_b7_half_loop_symmetry.py"
OUT=ROOT/"audits/GEOM_NARESSI_37_B7_HALF_LOOP_SYMMETRY.json"
def test_b7_half_loop_symmetry():
    subprocess.run([sys.executable,str(SCRIPT)],cwd=ROOT,check=True)
    d=json.loads(OUT.read_text(encoding="utf-8"))
    assert d["S_square_error"]<1e-12
    assert d["S_orthogonality_error"]<1e-12
    assert d["H(theta+pi)=S H(theta) S^T maximum_frobenius_defect"]<1e-8
    assert d["S_kernel_to_endpoint_projector_residual"]<1e-7
    assert d["induced_matrix_orthogonality_error"]<1e-7
    # Involution and 2+2 split are intentionally diagnostic, not assumed.
