import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_c60_q6_vertex_bijection import main


def test_c60_q6_bijection_audit(tmp_path, monkeypatch):
    monkeypatch.setattr(
        "audit_c60_q6_vertex_bijection.OUT",
        tmp_path,
    )
    import audit_c60_q6_vertex_bijection as mod
    mod.OUT = tmp_path
    main()
    report = json.loads((tmp_path / "c60_q6_vertex_bijection.json").read_text())

    c60 = report["c60"]
    assert c60["vertices"] == 60 and c60["edges"] == 90
    assert c60["degree_set"] == [3]
    assert c60["five_cycles_raw_count"] == 24  # 12 pentagons x 2 orientazioni

    grp = report["icosahedral_group"]
    assert grp["rotations_generated"] == 60
    assert grp["distinct_vertex_permutations"] == 60
    assert grp["match_failures"] == 0
    assert grp["orbit_sizes"] == [60]
    assert grp["stabilizer_size_min"] == 1
    assert grp["stabilizer_size_max"] == 1

    q6 = report["q6"]
    assert q6["vertices"] == 64
    assert q6["hypercube_edges"] == 192
    assert q6["bipartition"] == [32, 32]

    obs = report["obstruction"]
    assert obs["q6_bipartite"] is True
    assert obs["c60_has_five_cycles"] is True
    assert obs["adjacency_preserving_injection_possible"] is False
