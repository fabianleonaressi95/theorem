# T301 — Snub–Jessen–Q6 geometric atlas extension

**Status:** PASS_EXACT_LANDMARKS_WITH_GLOBAL_BRIDGES_OPEN  
**Base:** main  
**Dependencies:** T156, T241, T257-GEO, T264, T276E.

## Purpose

This module joins the already-audited snub-cube incidence branch to the exact Stachel/Jessen parameter landmarks and records the still-open Q6 chirality question. It extends, rather than replaces, the earlier atlases.

## 1. Snub cube: certified scope

The snub cube has f-vector
\[
(V,E,F)=(24,60,38),\qquad V-E+F=2,
\]
with 6 square and 32 triangular faces.

T156 exhaustively tested all 2^12 = 4096 diagonal assignments in the twelve relevant rhombicuboctahedral squares. Exactly two alternating patterns give the target snub-cube vertex-face incidence:
\[
010101010101,\qquad 101010101010.
\]
This is an exact finite incidence certificate.

T241 adds a metric obstruction: the fixed-vertex split has 48 unit edges and 12 edges of length sqrt(2), while the regular unit-edge snub cube has 60 unit edges. Therefore the induced incidence maps are not Euclidean similarities under that fixed-vertex realization.

**Boundary:** two incidence patterns are certified; their classification as geometric enantiomorphs under an explicitly constructed orientation-reversing isometry remains open. The left/right Q6 exchange is not yet proved to implement snub chirality.

## 2. Jessen branch: exact Stachel landmarks

Keep the convex regular icosahedron and Jessen's non-convex orthogonal icosahedron distinct.

The Stachel edge-division parameter has shape ratio
\[
r(t)=\frac{\max(t,1-t)}{\min(t,1-t)}.
\]
At t=1/3 and t=2/3, r(t)=2, matching the Jessen vertex-set shape with coordinate magnitudes (2,1,0), up to a common scale.

The exact existing T276E certificate gives:
- t=1/3: direct Jessen vertex-set similarity, tau=pi/6;
- t=2/3: reflected Jessen vertex-set similarity, tau=pi/2.

The corresponding tracked Stachel point is
\[
a_{13}(1/3)=\left(\frac{\sqrt3}{3},\frac23,\frac{\sqrt2}{3}\right),
\quad
a_{13}(2/3)=\left(0,-\frac13,\frac{2\sqrt2}{3}\right),
\]
and both have squared norm exactly 1.

This proves a vertex-set shape correspondence at two parameter landmarks. It does **not** prove that Stachel's twelve connectors are Jessen's twelve isosceles faces, that all hinge constraints agree, or that the completed 20-face Jessen polyhedron belongs to the same rigid-panel mechanism.

The classical branch is recorded separately:
\[
\text{cuboctahedron}\longrightarrow
\text{Jessen icosahedron}\longrightarrow
\text{octahedron}.
\]
It must not be conflated with the proposed extended sequence O -> I -> CO -> SC -> RCO.

## 3. Q6 two-channel question

The Q6 carrier remains
\[
Q6=\mathbb F_2^3\times\mathbb F_2^3,\qquad
64=1+7_L+7_R+49.
\]
The left/right exchange is an abstract involution. The research question is whether a suitably defined geometric chirality representation of the two snub branches intertwines with this exchange.

No such intertwiner is claimed here. In particular:
- a pair of incidence patterns is not by itself a proof of mirror-image geometry;
- a discrete swap of Q6 factors is not by itself a spatial reflection;
- the vesica, Möbius, torus and 600-cell links remain separate open constructions.

## 4. Reproduction

Run:
    python3 -m unittest tests.test_t301_snub_jessen_q6_atlas -v
    python3 scripts/audit_t301_snub_jessen_q6_atlas.py

The audit uses the Python standard library and reuses the exact T276E vertex-set certificate.

## 5. Epistemic ledger

| Claim | Status |
|---|---|
| Registered f-vectors and Euler characteristics | EXACT_CERTIFICATE |
| Two alternating snub incidence patterns (T156) | EXACT_CERTIFICATE |
| Fixed-vertex split vs regular snub metric obstruction (T241) | EXACT_CERTIFICATE under stated coordinate models |
| Stachel/Jessen vertex-set similarity at t=1/3,2/3 (T276E) | EXACT_CERTIFICATE |
| Full 20-face Stachel/Jessen rigid-linkage identity | OPEN |
| Snub patterns classified as geometric enantiomorphs | OPEN |
| Q6 left/right exchange realizes snub chirality | OPEN |
| Continuous extended Jitterbug and global Q6/Möbius/toroidal/600-cell bridge | OPEN |

No item is promoted to PROVED by this module.
