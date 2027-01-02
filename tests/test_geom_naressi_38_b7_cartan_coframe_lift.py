import json, subprocess, sys, math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"scripts/audits/geom_naressi_38_b7_cartan_coframe_lift.py"
OUT=ROOT/"audits/GEOM_NARESSI_38_B7_CARTAN_COFRAME_LIFT.json"

def test_current_b7_candidate_is_orthogonal_but_not_an_intertwiner():
    subprocess.run([sys.executable,str(SCRIPT)],cwd=ROOT,check=True)
    d=json.loads(OUT.read_text(encoding="utf-8"))
    # The ambient coframe blocks are orthogonal, but the current candidate
    # fails the stronger BGTD/operator covariance and half-loop conditions.
    assert d["max_S_orthogonality_error"] < 1e-7
    assert d["max_S_reverse_composition_error"] > 1e-3
    assert d["max_family_covariance_frobenius"] > 1e-3
    assert d["endpoint_kernel_seam_residual"] > 1e-3
    assert d["induced_involution_error"] > 1e-3
    paths=d["equivariant_vertex_star_paths"]
    assert set(paths)=={"A","B","v0","v1","v2","v3","v4","v5","v6"}
    assert all(item["equivariant"] for key,item in paths.items() if key!="v3")
    assert paths["v3"]["equivariant"] is False
    assert paths["v3"]["no_equivariant_shortest_path"] is True
    assert paths["v3"]["path"] == ["L3","L2","U2"]
    assert paths["v3"]["reflected_path"] == ["L3","U3","U2"]
    assert paths["v3"]["shortest_path_count"] == 2
    assert paths["v3"]["fixed_faces_in_star"] == []
    assert paths["v3"]["involution_invariant_star_edges"] == []
    assert paths["v3"]["no_equivariant_walk_by_midpoint_obstruction"] is True
    c=d["BGTD_connection_half_turn_audit"]["max_abs_wrapped_residual"]
    assert math.isfinite(c)
    assert 0.0 <= c <= math.pi
