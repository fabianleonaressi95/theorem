# T323 — Exact finite-motion certificate for Stachel's tetrahedral branch M_T

**Status: EXACT_CERTIFICATE.** This is the exact finite-motion counterpart of the previous M_O certificate, restricted to the physical tetrahedral branch.

## Statement

For every \(0<r<1/2\), the Stachel tetrahedral construction defines a simultaneous configuration of the ideal linkage with 8 rigid triangular panels, 12 binary DAP sectors, and 24 revolute incidences. The family is nonconstant modulo global \(SE(3)\).

Set
\[
q(r)=3r^2-3r+1,\qquad L(r)=q(r)^{-1/2}.
\]
Use the regular tetrahedron with vertices proportional to
\((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)\), scaled so its edge length is \(L(r)\). For each outward-oriented face cycle \((A,B,C)\), the two panel triples are
\[
P_+(r)=((1-r)A+rB,\ (1-r)B+rC,\ (1-r)C+rA),
\]
\[
P_-(r)=(rA+(1-r)B,\ rB+(1-r)C,\ rC+(1-r)A).
\]
The material normal of the minus panel is reversed.

## Exact certificate

The SymPy audit uses exact radicals and rational functions; it performs no floating-point sampling. It verifies:

1. All 8 panel triangles have all three squared side lengths exactly \(1\).
2. Their oriented normals are exactly the outward tetrahedral face normals for \(P_+\), and their negatives for \(P_-\).
3. On every tetrahedron edge, complementary fractions \(r\) and \(1-r\) identify exactly two shared hinge points. There are exactly 12 such points, each shared by one plus and one minus panel.
4. At each shared point the two revolute-axis lines intersect, and their oriented normal dot product is exactly \(+1/3\). The acute angle between the unoriented axis lines is therefore \(\arccos(1/3)\).
5. Each panel's three revolute axes pass through its three vertices and are parallel to its panel normal. Their pairwise offsets are exactly the unit panel side lengths. Each DAP is a binary rigid link whose two axes intersect and have the same fixed included angle.

Thus the 8 panel bodies and 12 DAP bodies realize all 24 revolute incidences simultaneously for every \(r\in(0,1/2)\).

## The motion is genuinely nontrivial

The centroid of either complementary panel on a tetrahedral face equals that face's centroid, independently of \(r\). For two adjacent tetrahedral faces, the squared distance between their panel centroids is
\[
d(r)^2=\frac{1}{9(3r^2-3r+1)}.
\]
It varies from \(1/9\) at the limiting value \(r=0\) to \(4/9\) at \(r=1/2\). Since a global rigid motion preserves this distance, the family is not a global \(SE(3)\) motion or a reparametrization of one pose.

## Reproduction

```bash
python3 -m pip install sympy
python3 scripts/audits/t323_exact_stachel_mt_finite_motion.py
```

## Relation to the M_O branch

This certificate establishes finite motion on \(M_T\) independently of the M_O certificate. It does **not** splice the branches together. The existing signed-trace audit shows that the algebraic intersection of the two trace curves is outside the physical segment-fraction interval \(0\le r\le1/2\); the endpoint audits also show different panel-plane multiplicities and DAP axis-pair multisets. A path in the full 3-D configuration space connecting the two branches remains **OPEN**.

## Epistemic boundary

- **EXACT_CERTIFICATE:** nonconstant finite one-parameter ideal \(M_T\) configuration family for \(0<r<1/2\).
- **OPEN:** classification of the complete configuration space; singular endpoint continuation; any M_O-to-M_T reconfiguration outside the two displayed branch curves; CAD/metrology, collision clearance, actuation, loads, and dynamics; global spinorial holonomy.
