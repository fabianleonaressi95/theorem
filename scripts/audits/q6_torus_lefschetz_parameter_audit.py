#!/usr/bin/env python3
"""Exact check of an explicit linear system of parameters for the Csaszar torus."""
from pathlib import Path
import json
facets=set()
for base in ((0,1,3),(0,2,3)):
    for shift in range(7):
        facets.add(tuple(sorted((x+shift)%7 for x in base)))
facets=sorted(facets)
assert len(facets)==14
forms=[[1]*7,list(range(7)),[i*i for i in range(7)]]
checks=[]
for facet in facets:
    i,j,k=facet
    determinant=(j-i)*(k-i)*(k-j)
    assert determinant != 0
    checks.append({"facet":list(facet),"determinant":determinant})
assert len(checks)==14 and len({tuple(c["facet"]) for c in checks})==14
result={
 "object":"Csaszar 7-vertex torus triangulation",
 "status":"EXACT_PARAMETER_SYSTEM_CHECK",
 "coefficient_field":"QQ",
 "linear_parameters":[
  {"name":"theta_0","coefficients":forms[0]},
  {"name":"theta_1","coefficients":forms[1]},
  {"name":"theta_2","coefficients":forms[2]}],
 "restriction_determinant":"(j-i)(k-i)(k-j) for each facet {i,j,k}",
 "facet_checks":checks,"all_facet_restrictions_invertible":True,
 "conclusion":"The three linear forms are a linear system of parameters for the 3-dimensional Stanley-Reisner face ring.",
 "next_algebraic_object":"A = QQ[Delta]/(theta_0,theta_1,theta_2)",
 "interior_socle_step":"Compute the interior socle using Adiprasito Section 3 before forming B.",
 "not_computed":["interior socle basis","graded dimensions of B","Lefschetz element","ranks of multiplication maps","genericity/open-dense condition"],
 "theorem_9_2_scope":"A rational-manifold realization in the required ambient setting must be verified separately."
}
Path("audits").mkdir(exist_ok=True)
Path("audits/Q6_TORUS_LEFSCHETZ_PARAMETER_AUDIT.json").write_text(json.dumps(result,indent=2)+"\n")
print("14/14 facet restrictions have nonzero Vandermonde determinant.")
print("theta_0=sum x_i; theta_1=sum i*x_i; theta_2=sum i^2*x_i")
print("STATUS: EXACT_PARAMETER_SYSTEM_CHECK; socle/Lefschetz ranks OPEN")
