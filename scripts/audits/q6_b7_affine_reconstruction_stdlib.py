#!/usr/bin/env python3
"""Exact, stdlib-only affine certificate for the heptagonal bipyramid B7.

Certifies rational coordinates, cyclic order, all 14 supporting facets,
incidence counts, Euler characteristic, and vertex degrees.
It intentionally does not compute sheaf curvature: that requires the
paper's parallel-neighbor lists and restriction-map convention to be audited.
"""
from fractions import Fraction as F

N = 7
ts = [F(k) for k in (-3, -2, -1, 0, 1, 2, 3)]
def p(t):
    d = 1 + t*t
    return ((1-t*t)/d, 2*t/d, F(0))
v = [p(t) for t in ts]
A, B = (F(0), F(0), F(1)), (F(0), F(0), F(-1))
names = ["A", "B"] + [f"v{i}" for i in range(N)]
coords = {"A": A, "B": B, **{f"v{i}": v[i] for i in range(N)}}

def sub(x, y):
    return tuple(x[i]-y[i] for i in range(3))
def det(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
          - a[1]*(b[0]*c[2]-b[2]*c[0])
          + a[2]*(b[0]*c[1]-b[1]*c[0]))

assert len(set(v)) == 7
assert all(x*x+y*y == 1 and z == 0 for x,y,z in v)

faces = []
for i in range(N):
    faces.append(("A", f"v{i}", f"v{(i+1)%N}"))
for i in range(N):
    faces.append(("B", f"v{(i+1)%N}", f"v{i}"))

for f in faces:
    p0,p1,p2 = (coords[x] for x in f)
    ds = [det(sub(p1,p0), sub(p2,p0), sub(coords[x],p0))
          for x in names if x not in f]
    assert all(d < 0 for d in ds) or all(d > 0 for d in ds)

edges = set()
for i in range(N):
    edges.add(frozenset((f"v{i}", f"v{(i+1)%N}")))
    edges.add(frozenset(("A", f"v{i}")))
    edges.add(frozenset(("B", f"v{i}")))
assert len(names) == 9 and len(edges) == 21 and len(faces) == 14

incidence = {e: sum(set(e).issubset(set(f)) for f in faces) for e in edges}
assert all(k == 2 for k in incidence.values())
degrees = {x: sum(x in e for e in edges) for x in names}
assert degrees["A"] == degrees["B"] == 7
assert all(degrees[f"v{i}"] == 4 for i in range(N))
assert len(names)-len(edges)+len(faces) == 2

print("AFFINE B7 CERTIFICATE: PASS")
print("coordinates: rational; seven equatorial points on unit circle")
print("strict supporting triangular facets:", len(faces))
print("V,E,F:", len(names), len(edges), len(faces))
print("each edge belongs to two facets: PASS")
print("vertex degrees:", degrees)
print("Euler characteristic:", len(names)-len(edges)+len(faces))
print("No sheaf-curvature claim is made by this script.")
