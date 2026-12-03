import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from audit_c60_graph_huckel_bridge import audit_bridge

def test_graph_spectrum_huckel_bridge():
    r=audit_bridge()
    assert r["stone_wales"]["labelled_moves"]==30
    assert r["stone_wales"]["unlabelled_postgraph_classes"]==1
    assert r["stone_wales"]["pentagon_adjacencies"]==2
    assert abs(r["stone_wales"]["huckel_gap_drop_percent"]-57.91)<0.02
    assert r["stone_wales"]["labelled_move_spreads"]["huckel_gap_over_t"]<1e-10
    assert r["stone_wales"]["labelled_move_spreads"]["site_population_anisotropy"]<1e-10
    assert all(not x["same_spectrum"] for x in r["stone_wales"]["dual_spectral_distances"].values())
    assert r["dft_next_step"]["status"]=="not_run"
