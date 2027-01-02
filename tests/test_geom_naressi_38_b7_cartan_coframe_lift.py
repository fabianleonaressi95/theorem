import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"scripts/audits/geom_naressi_38_b7_cartan_coframe_lift.py"
OUT=ROOT/"audits/GEOM_NARESSI_38_B7_CARTAN_COFRAME_LIFT.json"

def test_derived_b7_coframe_lift():
    subprocess.run([sys.executable,str(SCRIPT)],cwd=ROOT,check=True)
    d=json.loads(OUT.read_text(encoding="utf-8"))
    assert d["max_S_reverse_composition_error"]<1e-7
    assert d["max_S_orthogonality_error"]<1e-7
    assert d["minimum_spectral_gap"]>1e-6
    assert d["minimum_adjacent_Kato_overlap"]>0.99
    assert d["max_family_covariance_frobenius"]<1e-5
    assert d["endpoint_kernel_seam_residual"]<1e-5
    assert d["induced_orthogonality_error"]<1e-5
    assert d["induced_involution_error"]<1e-5
