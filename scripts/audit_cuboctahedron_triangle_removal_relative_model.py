"""Audit relative cellular model for cuboctahedron triangle removal."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"cuboctahedron_triangle_removal_relative_model.json"
def audit():
 d=json.loads(DATA.read_text(encoding="utf-8")); a=d["exact_checks"]; p=d["relative_pair"]
 assert a["every_edge_has_one_triangle_and_one_square"] is True
 assert a["edge_count"]==24 and a["triangle_count"]==8 and a["square_count"]==6
 assert len(d["edge_adjacency"])==24
 assert all(x["triangle"] and x["square"] for x in d["edge_adjacency"])
 assert p["relative_chain_groups"]["C2"].startswith("Z^6")
 assert p["relative_chain_groups"]["C1"]=="0" and p["relative_chain_groups"]["C0"]=="0"
 assert p["relative_boundary_matrices"]["d2"]=="0_(0x6)"
 return {"status":"PASS","edge_triangle_square_pairs":24,"removed_triangles":8,"retained_square_generators":6,"relative_C2_rank":6,"relative_d2_zero":True,"panel_h_to_cube_map":"OPEN"}
if __name__=="__main__":
 print(json.dumps(audit(),indent=2,sort_keys=True))
