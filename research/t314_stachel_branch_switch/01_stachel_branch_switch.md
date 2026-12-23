# T314 — Stachel branch-switch transformation in trace space

## Source equations

Stachel's two trace branches use the unit-triangle quadratic form
\[
Q(a,b)=a^2-ab+b^2=1.
\]
The octahedral branch is `M_O: (a_2,b_2)=(a_1,b_1)`. The tetrahedral branch is
`M_T: (a_2,b_2)=(-b_1,-a_1)`. The induced map is
\[
S(a,b)=(-b,-a),\qquad S=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}.
\]

## Exact result: an isometric reflection, not a singular map

With
\[
G=\begin{pmatrix}1&-1/2\\-1/2&1\end{pmatrix},\quad Q(x)=x^TGx,
\]
the rational audit verifies
\[
S^2=I,\qquad \det S=-1,\qquad S^TGS=G.
\]
It also preserves the oriented trace difference: (-b)-(-a)=a-b.
Thus S is a nonsingular orientation-reversing isometry. Its determinant is never zero: S itself cannot be the sought kinematic singularity.

## Exact algebraic branch intersection and tangent test

The fixed locus is a=-b. Its intersection with Q=1 is
\[
(a,b)=\pm(1,-1)/\sqrt3.
\]
View the branch curves in four-dimensional signed-trace space:
\[
C_O(x)=(x,x),\qquad C_T(x)=(x,Sx),\qquad Q(x)=1.
\]
At either fixed point, a tangent to Q=1 is parallel to v=(1,1). The lifted tangents are
\[
T_O=(1,1,1,1),\qquad T_T=(1,1,-1,-1).
\]
Their dot product is zero; the 2-by-2 minor from coordinates 1 and 3 is -2. Hence the curves meet **transversely** in signed-trace space; they do not share a tangent line. This is an exact rational certificate, not a numerical rank estimate.

## Physical-domain obstruction

For the physical tetrahedral parametrization,
\[
a_1=rL,\quad b_1=(1-r)L,\quad
L=(3r^2-3r+1)^{-1/2},\quad 0\le r\le\tfrac12,
\]
both a_1 and b_1 are nonnegative and not simultaneously zero. The fixed-locus equation a_1=-b_1 therefore has no physical solution. The algebraic intersection belongs to the signed trace closure, not to the physical M_T segment-fraction branch.

## Epistemic status

- **EXACT:** S is an involutive metric isometry with determinant -1.
- **EXACT:** the signed-trace branch curves have two transverse algebraic intersections; their lifted tangent lines are distinct (orthogonal in the chosen Euclidean coordinates).
- **EXACT:** neither intersection lies in the physical M_T interval 0<=r<=1/2.
- **OPEN:** whether another path in the full 3-D configuration space, leaving the two one-parameter Stachel branches, can connect the mechanisms while preserving all 24 revolute incidences.
- **OPEN:** whether a DAP-preserving singular reconfiguration exists, and whether a closed 20-body path has nontrivial global SU(2) holonomy.

The T312 endpoint obstruction remains independent: the common octahedral polyhedron has different panel-plane multiplicities and different local DAP axis-pair multisets in M_O and M_T. A trace-space isometry does not supply a permutation of the 20 rigid bodies or a map of their hinge incidences.

## Reproduction

Run from the repository root:
```sh
python3 scripts/audits/t314_stachel_branch_switch.py
```
The script uses only the Python standard library and fractions.Fraction.
