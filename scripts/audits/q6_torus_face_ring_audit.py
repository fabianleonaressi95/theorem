#!/usr/bin/env python3
"""Exact combinatorial audit of the 7-vertex Csaszar torus and face ring."""
from collections import Counter
from itertools import combinations
from math import comb
import json
from pathlib import Path
facets=set()
for base in ((0,1,3),(0,2,3)):
    for s in range(7): facets.add(tuple(sorted((x+s)%7 for x in base)))
facets=sorted(facets)
ec=Counter(e for f in facets for e in combinations(f,2))
nonfaces=sorted(set(combinations(range(7),3))-set(facets))
links={}
for v in range(7):
    le=[tuple(sorted(set(f)-{v})) for f in facets if v in f]
    lv={x for e in le for x in e}; deg=Counter(x for e in le for x in e)
    reached={next(iter(lv)}}
    changed=True
    while changed:
        changed=False
        for a,b in le:
            if a in reached and b not in reached: reached.add(b); changed=True
            if b in reached and a not in reached: reached.add(a); changed=True
    assert len(lv)==6 and len(le)==6 and set(deg.values())=={2} and reached==lv
    links[str(v)]={"vertices":6,"edges":6,"connected":True,"degree":2}
assert len(facets)==14 and len(ec)==21 and set(ec.values())=={2} and len(nonfaces)==21
f=[1,7,21,14]
h=[sum((-1)**(i-j)*comb(3-j,i-j)*f[j] for j in range(i+1)) for i in range(4)]
assert h==[1,4,10,-1]
data={"object":"Csaszar 7-vertex torus triangulation","status":"EXACT_COMBINATORIAL",
"vertices":list(range(7)),"facets_mod_7":[list(x) for x in facets],"f_vector":f,
"euler_characteristic":0,"vertex_links":links,
"stanley_reisner_ring":{"presentation":"k[x0,...,x6]/I_Delta","minimal_nonface_triples":[list(x) for x in nonfaces],"minimal_generator_count":21,"krull_dimension":3,"h_vector":h},
"adiprasito_theorem_9_2":{"d":3,"k":[0,1],"status":"FRAMEWORK_ONLY"},
"not_claimed":["Artinian/socle reduction chosen","Lefschetz element or rank computed","isomorphism with Q6 60-dimensional quotient","optical or physiological realization"]}
Path("audits").mkdir(exist_ok=True)
Path("audits/Q6_TORUS_FACE_RING_AUDIT.json").write_text(json.dumps(data,indent=2)+"\n")
print("Csaszar torus: V=7 E=21 F=14; 7 vertex links are 6-cycles")
print("Stanley-Reisner ideal: 21 minimal cubic nonfaces; Krull dimension 3")
print("f-vector:",f,"h-vector:",h,"Euler characteristic: 0")
print("STATUS: EXACT_COMBINATORIAL; Lefschetz computation OPEN")
