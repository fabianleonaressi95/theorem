#!/usr/bin/env python3
import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SCRIPT=ROOT/"scripts/audits/geom_naressi_36_b7_kato_audit.py"
OUT=ROOT/"audits/GEOM_NARESSI_36_B7_KATO_AUDIT.json"
def test_b7_kato_spectral_loop():
    subprocess.run([sys.executable,str(SCRIPT)],cwd=ROOT,check=True)
    d=json.loads(OUT.read_text(encoding="utf-8"))
    assert d["zero_cluster_rank_each_sample"]==4
    assert d["minimum_nonzero_spectral_gap"]>1e-8
    assert d["minimum_adjacent_subspace_overlap_singular_value"]>1e-8
    assert d["endpoint_projector_frobenius_error"]<1e-8
    assert d["kato_holonomy_orthogonality_error"]<1e-7
    assert len(d["kato_holonomy_4x4"])==4
