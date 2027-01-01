# GEOM-BB-28 — Simplicial subdivision transgression Q8 → V4 on Q6

**Parent:** GEOM-BB-27 / PR #2032.  
**Branch:** `research/q6-q8-simplicial-subdivision-transgression-v01`.  
**Scope:** construct an explicit simplicial subdivision chain map for the Q6 cubical complex, evaluate the Q8 central face discrepancy on its simplices, and compare the resulting cochain with the cubical Bianchi correction and the existing B7 → Q6 chain map T386.7.

## 1. Subdivision chain map

For an oriented square ((x;a,b)), (a<b), write
[
v_0=x,quad v_1=x+e_a,quad v_2=x+e_b,quad v_3=x+e_a+e_b.
]
Use the oriented subdivision
[
S_2[x;a,b]=[v_0v_1v_3]+[v_0v_3v_2].
]

For an oriented cube ((x;a,b,c)), use the staircase subdivision
[
S_3[x;a,b,c]=sum_{piin S_3}operatorname{sgn}(pi)
[v_0,v_1^pi,v_2^pi,v_3],
]
where the vertices are obtained by adding the coordinate directions in the order (pi).

The audit verifies the integral chain identity
[
partial S_3=S_2partial
]
on all 160 Q6 cubes. Thus the induced cochain pushforward (P_k(c)(sigma)=c(S_ksigma)) commutes with coboundary in the tested degrees.

## 2. Simplicial Q8 factor-set defect

For every oriented simplex edge (u	o v), define its Q8 lift by the ordered product of coordinate links along the increasing-axis path. For a triangle ([u,v,w]), set
[
H_{uvw}=q_{uv}q_{vw}q_{uw}^{-1},qquad
eta_s([u,v,w])=H_{uvw}s(pi(H_{uvw}))^{-1}.
]
Because (pi(H_{uvw})=0in V_4), (eta_sinker(Q_8	o V_4)={pm1}). The edge lifts on simplex diagonals are fixed by the same canonical monotone-path rule, so this is a completely specified finite simplicial 2-cochain, not an ordinary pullback along a flat (V_4)-cocycle.

The cubical face value is recovered exactly by
[
P_2(eta_s)(x;a,b)
=eta_s([v_0v_1v_3])eta_s([v_0v_3v_2])
=eta_s^{square}(x;a,b).
]
The first triangle is the canonical path triangle; the second carries the square holonomy.

## 3. Three-dimensional comparison

The cubical central correction (B) is subdivided by placing its value on the second triangle of each square and (+1) on the first triangle and on interior triangles. The induced degree-three pushforward satisfies
[
P_3(deta_s)=d(P_2eta_s)=deta_s^square,
qquad
P_3(dB_{m simp})=dB.
]
For all eight normalized sections and both Q8 channels, the audit verifies equality of these two pushed-forward 3-cochains on all 160 cubes. This is the explicit subdivision-level cochain map requested by GEOM-BB-27.

A useful qualification: the equality (deta_s=dB) need not hold tetrahedron-by-tetrahedron for the chosen simplicial representatives. There are 640 local tetrahedral discrepancies over the exhaustive section/channel enumeration; they cancel under the subdivision pushforward on each cubical 3-cell. The invariant is the cubical 3-defect, not a chosen local tetrahedral representative.

## 4. B7 comparison through T386.7

The existing exact exchange-equivariant chain map T386.7 sends the weighted fundamental class of the heptagonal bipyramid to
[
z=partial c_{012}-partial c_{345}in C_2(Q_6;mathbb Z),
qquad partial z=0,quad Sz=-z.
]
The audit reruns the T386.7 chain-map certificate and evaluates the mod-2 pairing of the Q8 face obstruction with (z) for all eight normalized sections. In every case there are six negative face values on the 12-face support, but their total parity is zero:
[
langle areta_s,zangle=0inmathbb F_2.
]
Equivalently, the two channel-cube contributions cancel on the B7 fundamental-class image.

This is an exact B7/Q6 compatibility statement for the **central (mathbb F_2)-valued face obstruction**. It is not an identification with B7 Cartan torsion.

## 5. Epistemic boundary

- **EXACT_CERTIFICATE:** integral cubical-to-simplicial subdivision chain map on all 160 cubes.
- **EXACT_CERTIFICATE:** simplicial Q8 face defects push forward to the cubical (eta_s) on all 240 squares, for eight sections and both channels.
- **EXACT_CERTIFICATE:** degree-three pushforward of (deta_s) equals (dB) on all 160 cubes, for all eight sections and both channels.
- **EXACT_CERTIFICATE:** T386.7 B7 fundamental-class image and zero mod-2 obstruction pairing for all eight sections.
- **OPEN:** a canonical coefficient map from the B7 Cartan torsion (T^alphain C^2(B_7;mathbb R^2)) to the Q6 (mathbb F_2)-valued obstruction; the degrees and coefficient systems differ.
- **OPEN:** the exact definition/domain/codomain of the separately named B7 operator “T381” is not identified in the source dossier, so no equivalence claim is made.
- **OPEN:** a full weak 2-functor/classifying-space map beyond this explicit finite simplicial subdivision model.

## 6. Reproduction

```bash
python scripts/audit_q6_q8_simplicial_subdivision_transgression.py
python -m unittest tests.test_q6_q8_simplicial_subdivision_transgression -v
```
