# T335 — Exact coordinate derivation of the frozen scalar witness

## Frozen labels

T333 selects one fixed entry of the 24-by-24 hinge-point distance matrix:
- A = (panel (-1,-1,-1), DAP 3)
- B = (panel (1,-1,-1), DAP 5)

T335 traces these labels through the T324 incidence correspondence to two
specific joints of the tetrahedral M_T construction. The DAP origins are the
shared tetrahedral edge points, and the panel/DAP coincidence constraints
identify the same hinge point from either incident body.

## Exact coordinates

The regular tetrahedron vertices are
\[
V_0=(1,1,1),\;V_1=(1,-1,-1),\;
V_2=(-1,1,-1),\;V_3=(-1,-1,1),
\]
with common scale
\[
\frac{1}{2\sqrt2\sqrt{q(r)}},\qquad q(r)=3r^2-3r+1.
\]
Each hinge point on edge (i,j) has numerator
\[
N_{ij}(r)=(1-s(r))V_i+s(r)V_j,
\qquad s(r)\in\{r,1-r\}.
\]
The audit resolves the two fixed labels to their exact edge keys, computes
the three coordinate-difference polynomials with integer coefficients, and
checks the identity
\[
\sum_{k=1}^3(N_{A,k}(r)-N_{B,k}(r))^2=8r^2.
\]
Since the common coordinate denominator is \(2\sqrt2\sqrt q\), this yields
\[
d(A,B)^2=\frac{8r^2}{8q(r)}
=\frac{r^2}{3r^2-3r+1},
\qquad
d(A,B)=\frac{r}{\sqrt{3r^2-3r+1}}.
\]

## Consequence

Combining this exact geometric identity with the exact calculus in T334:
\[
f'(r)=\frac{2-3r}{2q(r)^{3/2}}>0,
\quad 0\le r\le\frac12,
\]
and f(0)=0, f(1/2)=1, so the candidate distance is at most 1.
The M_O fixed entry is \(\sqrt3\), hence the exact fixed-witness gap is
bounded below by \(\sqrt3-1>0\).

## Epistemic boundary

- EXACT: integer-polynomial identity for the two source tetrahedral edge
  points and exact finite incidence trace of the frozen labels.
- NUMERIC: spot-check against floating-point mt_build output.
- OPEN: global connectedness or existence of a finite path in the full
  20-body/24-hinge configuration variety. A separated scalar invariant
  rules out a path within the frozen invariant-preserving family; it does
  not by itself prove the full configuration variety has no other route.
