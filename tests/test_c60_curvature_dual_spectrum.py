import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from audit_c60_curvature_dual_spectrum import run_audit


def test_c60_curvature_dual_spectrum():
    r=run_audit()
    assert r["admissible_labelled_flips"]==30
    assert r["all_30_candidate_spectra_equal_within_1e-9"]
    assert r["baseline"]["1.0"]["curvature_sum"]==12
    assert r["representative_sw"]["spectra"]["1.0"]["curvature_sum"]==12
    assert r["baseline"]["1.0"]["curvature_census"]=={"0":20,"1":12}
    assert r["representative_sw"]["spectra"]["1.0"]["curvature_census"]=={"0":20,"1":12}
    assert r["baseline"]["1.0"]["pentagon_adjacencies"]==0
    assert r["representative_sw"]["spectra"]["1.0"]["pentagon_adjacencies"]==2
