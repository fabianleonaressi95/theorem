"""Tests for the cuboctahedron triangle-removal relative model."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from audit_cuboctahedron_triangle_removal_relative_model import audit
def test_relative_chain_model():
 r=audit()
 assert r["status"]=="PASS"
 assert r["edge_triangle_square_pairs"]==24
 assert (r["removed_triangles"],r["retained_square_generators"])==(8,6)
 assert r["relative_C2_rank"]==6 and r["relative_d2_zero"]
 assert r["panel_h_to_cube_map"]=="OPEN"
