#!/usr/bin/env python3
"""Numerical audit for the Q6 binocular cellular-sheaf prototype."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.q6_sheaf_vision import Q6BinocularSheaf,q6_edges,q6_squares,sheaf_neural_layer

def main():
    flat=Q6BinocularSheaf.flat()
    conn=Q6BinocularSheaf.coordinate_rotations([.07,-.11,.19,.03,-.17,.13])
    x=[(float((i*7)%11),float((i*5)%13)) for i in range(64)]
    e=conn.energy(x)
    q=sum(a*b for v,w in zip(x,conn.laplacian(x)) for a,b in zip(v,w))
    report={"status":"PASS","scope":"rank-two cellular sheaf on Q6 1-skeleton",
      "arithmetic":"floating point; not an exact certificate","vertices":64,
      "edges":len(q6_edges()),"square_faces":len(q6_squares()),
      "partition":[1,7,7,49],"flat_curvature_energy":flat.curvature_energy(),
      "coordinate_rotation_curvature_energy":conn.curvature_energy(),
      "dirichlet_energy":e,"inner_product_laplacian":q,
      "energy_identity_residual":abs(e-q),
      "neural_layer_vertices":len(sheaf_neural_layer(x,conn)),
      "physiological_validation":"NOT_CLAIMED","trained_model":"NOT_IMPLEMENTED"}
    if abs(e-q)>1e-8: raise AssertionError("energy/Laplacian identity failed")
    if flat.curvature_energy()>1e-10 or conn.curvature_energy()>1e-10:
        raise AssertionError("flat connection has nonzero square holonomy")
    print(json.dumps(report,indent=2,sort_keys=True))

if __name__=="__main__": main()
