# Jitterbug's two tetrahedra inside the Q6 hexagram structure

**Status: EXACT STATIC IDENTIFICATION / DYNAMIC JITTERBUG LAW OPEN.**

This note makes the geometric identification explicit without confusing the
two Jitterbug tetrahedra with the 184,320 tetrahedra in the barycentric
triangulation of the ambient 3-manifold.

## 1. The two tetrahedra are the two parity classes of one trigram

A trigram state is a bit string (b=(b_0,b_1,b_2)\in\{0,1\}^3).
Represent its eight states by the vertices of a cube:
[
p(b)=((-1)^{b_0},(-1)^{b_1},(-1)^{b_2})\in\mathbb Q^3.
]
Partition the eight states by parity:
[
T_+=\{b: b_0+b_1+b_2\equiv0\pmod2\},\qquad
T_-=\{b: b_0+b_1+b_2\equiv1\pmod2\}.
]
Each set has four vertices. For either set, all six pairwise squared
distances are (8), and the tetrahedron volume is (8/3). Thus these are
two congruent regular tetrahedra, with opposite parity (the complementary
tetrahedral pair / stella-octangula configuration).

This is the static two-tetrahedron module meant here by the Jitterbug
identification. The cube's eight vertices are partitioned into the two
tetrahedra; they do not share vertices.

## 2. Their twelve edges are exactly the two diagonals on six square faces

Two vertices in the same parity class differ in exactly two bit positions.
They are therefore opposite corners of a unique square face of the trigram
cube. Consequently:
- the six edges of (T_+) are the even-parity diagonals of the six square
  faces;
- the six edges of (T_-) are the odd-parity diagonals of those same six
  square faces.

Each of the six squares carries both complementary diagonals, one from
each tetrahedron. This is the exact incidence bridge: the two tetrahedra
are encoded by the square-face geometry of the 3-cube, not by its twelve
Hamming-1 edges.

**Important:** these tetrahedral edges are face diagonals, not edges of the
Q3 graph. We must not silently identify them with the 1-skeleton of Q6.

## 3. Lift from one trigram to Q6 = T x T

Write a hexagram as an ordered pair ((u,v)\in T\times T), with each
trigram having eight states. Holding (v) fixed, the six upper-trigram
squares lift to six square plaquettes in that fibre. There are eight choices
of (v), hence
[
8\cdot6=48
]
upper-internal plaquettes. Holding (u) fixed gives another (48)
lower-internal plaquettes. The remaining (144) Q6 plaquettes are mixed
(one varying upper and one varying lower coordinate). Thus the Jitterbug
tetrahedral module has an exact, fibrewise realization inside the already
audited (48+48+144) plaquette decomposition.

This construction is compatible with, but does not replace, the K'un-based
state decomposition
[
64=1+7+7+49.
]
The two partitions answer different questions: parity identifies the
tetrahedral pair within a trigram; K'un identifies the distinguished
reference state in each trigram factor.

## 4. What is and is not certified

The script `scripts/audits/q6_jitterbug_tetrahedra.py` checks over exact
integer coordinates:
- the two four-vertex parity classes;
- regularity, squared edge length (8), and volume (8/3);
- all six square faces and the two complementary diagonal systems;
- the (48+48+144) lift to Q6;
- preservation of the independent K'un (1+7+7+49) count.

It does **not** yet certify a continuous Jitterbug trajectory, its angular
parameterization, a tensegrity realization, or a time-dependent stress.
The static pair should be treated as a geometric module to be incorporated
into the railway construction, not as an already-proved railway or
Lefschetz hypothesis.

It is also distinct from the (184{,}320) simplicial tetrahedra in the
barycentric triangulation of the double handlebody. Those are subdivision
tetrahedra; (T_+,T_-) are the two distinguished geometric tetrahedra of
the Jitterbug module.

## 5. Reproduction

```bash
python scripts/audits/q6_jitterbug_tetrahedra.py
```

Workflow: `.github/workflows/q6-jitterbug-tetrahedra.yml`.
