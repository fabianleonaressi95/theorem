"""Regression tests for the canonical cuboctahedron incidence model."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from audit_cuboctahedron_oriented_incidence import audit
def test_exact_oriented_incidence_model():
 r=audit()
 assert r["status"]=="PASS"
 assert (r["vertices"],r["edges"],r["faces"])==(12,24,14)
 assert (r["triangles"],r["squares"])==(8,6)
 assert r["every_edge_in_two_faces"] and r["boundary_squared_zero"]
 assert r["euler_characteristic"]==2
 assert r["stuart_panel_face_identity"]=="OPEN"
