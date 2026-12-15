import json, subprocess, sys
from pathlib import Path
from scripts.audit_q6_d6_binocular_fusion_diagnostics import auc_positive, BANDS

def test_regime_bands_are_disjoint_and_ordered():
    a,b,c=BANDS.values()
    assert a[1]<b[0]<b[1]<c[0]

def test_auc_ties_and_perfect_separation():
    assert auc_positive([1,1,1,1],[True,True,False,False])==0.5
    assert auc_positive([0,1,2,3],[False,False,True,True])==1.0

def test_controlled_diagnostic_audit():
    root=Path(__file__).resolve().parents[1]
    run=subprocess.run([sys.executable,str(root/"scripts/audit_q6_d6_binocular_fusion_diagnostics.py")],
        cwd=root,capture_output=True,text=True,check=False,timeout=180)
    assert run.returncode == 0, run.stderr
    report=json.loads(run.stdout)
    assert report["status"]=="NUMERIC_CONTROLLED_SYNTHETIC_DIAGNOSTIC"
    assert report["epistemic_limits"]["clinical_classes"]=="NOT_MODELED"
    assert report["protocol"]["stress_trials_used_for_fit"]==0
    assert report["operator"]["decomposition_reconstruction_error"]<1e-8
    assert report["operator"]["spherical_control_forman_frobenius_norm"]<1e-8
    assert sum(x["n"] for x in report["class_medians"].values())==1800
    assert all(0<=v<=1 for v in report["nonfusion_vs_other_auc"].values())
