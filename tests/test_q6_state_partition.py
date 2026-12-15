import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit_q6_state_partition as mod


def test_q6_partition(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "OUT", tmp_path)
    mod.main()
    r = json.loads((tmp_path / "q6_state_partition.json").read_text())

    assert r["canonical_blocks_sizes"] == {"B00": 1, "B10": 7, "B01": 7, "B11": 49}

    cands = {c["name"]: c for c in r["candidates"]}
    # tutte le scelte di 3 assi nel primo fattore danno lo stesso
    # vettore di intersezione (0,4,7,49)
    assert len(r["first_factor_intersection_vector_classes"]) == 1
    key = next(iter(r["first_factor_intersection_vector_classes"]))
    assert key == "(0, 4, 7, 49)"
    assert len(r["first_factor_intersection_vector_classes"][key]) == 35

    a = cands["axes=w1_in_first_factor"]
    assert a["sizes"] == {"radial": 1, "axes": 3, "vertices": 60}
    assert a["vertex_intersection_with_canonical_blocks"] == {
        "B00": 0, "B10": 4, "B01": 7, "B11": 49}
    # assi in un solo fattore: non preserva lo swap T x T
    assert "swap" not in a["partition_preserving_maps"]

    d = cands["axes=w1_diagonal"]
    # unica scelta che preserva anche lo swap dei fattori
    assert "swap" in d["partition_preserving_maps"]
    assert d["vertex_intersection_with_canonical_blocks"] == {
        "B00": 0, "B10": 7, "B01": 7, "B11": 46}
