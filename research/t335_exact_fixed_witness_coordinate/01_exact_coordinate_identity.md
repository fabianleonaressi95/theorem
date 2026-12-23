# T335 — Exact coordinate derivation of the frozen scalar witness

## Frozen labels and exact incidence trace

T333 selects one fixed entry of the 24-by-24 hinge-point distance matrix:
- A = (panel (-1,-1,-1), DAP 3)
- B = (panel (1,-1,-1), DAP 5)

The T324 finite incidence correspondence traces these labels to:
- A: source M_T joint index 7, source panel (0, plus), tetrahedron edge (1,2), fraction 1-r.
- B: source M_T joint index 3, source panel (1, minus), tetrahedron edge (0,2), fraction 1-r.

The source DAP origins are the shared tetrahedral edge points. The T324
panel/DAP coincidence constraints identify the same hinge point from either
incident body.

## Exact coordinates

Use the regular tetrahedron vertices
\[
V_0=(1,1,1),\quad V_1=(1,-1,-1),\quad
V_2=(-1,1,-1),\quad V_3=(-1,-1,1),
\]
scaled by the common factor
\[
\frac{1}{2\sqrt2\sqrt{q(r)}},\qquad q(r)=3r^2-3r+1.
\]

The two edge-point numerators are
\[
N_A(r)=rV_1+(1-r)V_2=(2r-1,1-2r,-1),
\]
\[
N_B(r)=rV_0+(1-r)V_2=(2r-1,1,2r-1).
\]
Therefore
\[
N_A(r)-N_B(r)=(0,-2r,-2r),
\]
and the exact integer-polynomial identity is
\[
\sum_{k=1}^3(N_{A,k}(r)-N_{B,k}(r))^2
=0^2+(-2r)^2+(-2r)^2=8r^2.
\]
The common coordinate denominator is \(2\sqrt2\sqrt{q(r)}\), so
\[
d(A,B)^2=\frac{8r^2}{8q(r)}
=\frac{r^2}{3r^2-3r+1},
\qquad
\boxed{d(A,B)=\frac{r}{\sqrt{3r^2-3r+1}}}.
\]

The CI checks the incidence trace and the polynomial identity using integer
coefficient arithmetic, with a separate floating-point spot-check against
the T312 builder at r=1/4.

## Continuous separation consequence

For \(f(r)=r/\sqrt{q(r)}\),
\[
q(r)=3\left(r-\frac12\right)^2+\frac14>0,
\qquad
f'(r)=\frac{2-3r}{2q(r)^{3/2}}>0
\]
on \([0,1/2]\). Since \(f(0)=0\) and \(f(1/2)=1\), we have
\[
0\le f(r)\le1.
\]
The fixed M_O entry is \(\sqrt3\). Thus the exact fixed-witness gap obeys
\[
\boxed{\sqrt3-f(r)\ge\sqrt3-1>0}.
\]

## Epistemic boundary

- EXACT: finite label-to-edge incidence trace, integer-polynomial coordinate
  identity, radical formula, and continuous lower bound for this fixed scalar.
- NUMERIC: spot-check against floating-point T312 construction.
- OPEN: global connectedness or existence of a finite path in the full
  20-body/24-hinge configuration variety. This scalar separates the two
  representatives within the tracked labelled family; it does not by itself
  prove that the entire configuration variety has no other route.
