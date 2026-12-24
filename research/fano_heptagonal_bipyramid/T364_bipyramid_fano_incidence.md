# T364 — Heptagonal bipyramid / Fano face-to-line incidence

## Exact construction

Let the equatorial vertices be \(v_i\), \(i\in\mathbb Z/7\), and let the two
apices be \(N,S\). The 14 triangular faces are
\[
F_i^N=(N,v_i,v_{i+1}),\qquad F_i^S=(S,v_i,v_{i+1}).
\]
The bipyramid has \((V,E,F)=(9,21,14)\) and Euler characteristic 2.

Use the Fano point labels \(p_i=\alpha^i\in\mathbb F_8^\times\), where
\(\alpha^3+\alpha+1=0\), in the basis \((1,\alpha,\alpha^2)\):
\[
(p_0,\ldots,p_6)=(1,2,4,3,6,7,5)
\]
with the integers denoting 3-bit vectors in \(\mathbb F_2^3\).
Since \(1+\alpha+\alpha^3=0\), the triple
\[
L_i=\{p_i,p_{i+1},p_{i+3}\}
\]
is a Fano line. The seven \(L_i\) are exactly the seven lines of the Fano
plane, and each contains exactly one edge of the equatorial 7-cycle,
\(\{p_i,p_{i+1}\}\).

## Face-to-line map

Define
\[
\Phi(F_i^N)=L_i,\qquad \Phi(F_i^S)=L_i.
\]
This is a surjection from the 14 faces to the 7 Fano lines with every fibre
of size 2. More precisely, the equatorial base edge of each triangular face
is contained in its assigned Fano line, and the third Fano point is the
unique completion of that edge.

**Important type distinction:** \(\Phi\) is a face-to-line incidence
correspondence, not a simplicial map from the bipyramid to the Fano plane.
The apices are not Fano points, and no vertex map is being asserted. The
two faces over a line are the north and south faces sharing that equatorial
base edge.

The cyclic rotation \(i\mapsto i+1\) acts compatibly on the seven Fano
points and lines (the Singer 7-cycle), so this correspondence is
\(C_7\)-equivariant.

## Exact verification

The companion script and unittest file verify:
- 9 vertices, 21 edges, 14 triangular faces, Euler characteristic 2;
- seven distinct nonzero Fano point labels and seven distinct Fano lines;
- a bijection between the seven equatorial edges and the seven Fano lines;
- each face's base edge is contained in its assigned line;
- each Fano line has exactly two face preimages;
- equivariance under the Singer rotation.

## What this does not prove

This does not construct a simplicial/cellular map from the bipyramid to the
Fano incidence complex, a cellular map from \(Q_6\) to the bipyramid, or an
intertwining of their Hodge Laplacians. In particular, a face-to-line
correspondence does not identify the bipyramid's 2-dimensional cellular
boundary with the Fano incidence operator. Those are separate constructions.

Classification: **EXACT_COMBINATORIAL** for the incidence correspondence;
**OPEN** for a Q6-to-bipyramid cellular/sheaf morphism and for Hodge transfer.
