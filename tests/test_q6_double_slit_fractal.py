import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import q6_double_slit_decoherence as ds
import q6_fractal_branching as fb


def test_double_slit_decoherence(tmp_path, monkeypatch):
    monkeypatch.setattr(ds, "OUT", tmp_path)
    ds.main()
    r = json.loads((tmp_path / "q6_double_slit_decoherence.json").read_text())
    v = r["verdicts"]
    assert v["T1_structure_7_7_49"]
    assert v["T2_interference_gamma1"]
    assert v["T3_attenuation"]
    assert v["duality_all"]
    # ordering of visibility
    assert (r["runs"]["gamma_1.0"]["visibility_central"]
            > r["runs"]["gamma_0.7"]["visibility_central"]
            > r["runs"]["gamma_0.4"]["visibility_central"]
            > r["runs"]["gamma_0.0"]["visibility_central"])
    assert r["runs"]["density_matrix"]["psd_all_gammas"]
    for g in ("1.0", "0.7", "0.4", "0.0"):
        assert r["runs"][f"gamma_{g}"]["duality_D2_plus_V2"] <= 1.0 + 1e-9


def test_fractal_branching(tmp_path, monkeypatch):
    monkeypatch.setattr(fb, "OUT", tmp_path)
    fb.main()
    r = json.loads((tmp_path / "q6_fractal_branching.json").read_text())
    levels = r["levels"]
    # support saturo al 50% per bipartizione dell'ipercubo
    assert all(l["support"] <= 32 for l in levels)
    # N_eff non cresce in modo esponenziale: saturazione
    assert max(l["N_eff"] for l in levels) < 25
    # coerenza fra rami iniziali non decade a zero: recoerenza
    g_last = r["branch_coherence"]["depth_7"]["mean_offdiag_abs_gamma"]
    assert g_last > 0.3
    # T non unitario: drift di norma limitato e riportato
    norms = [l["norm"] for l in levels[1:]]
    assert all(n < 2.0 for n in norms)
