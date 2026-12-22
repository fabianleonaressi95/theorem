# T303e — Frame-derived canonical Fano cap for the two parity tetrahedra

## New result: the diagonal line is selected by the panel normal

The earlier T303e chart selected a Fano diagonal line by fixing a coordinate axis. This revision removes that arbitrary choice. The eight Jitterbug panel labels are sign triples \(\epsilon=(a,b,c)\in\{\pm1\}^3\), and the ordered triangular panel frame has exact oriented normal sign formula
\[
n_\epsilon\sim(-bc,-ac,-ab).
\]
This is the sign-level normal formula induced by the panel frame convention in `audits/jitterbug_panel_frames.py`. Convert each normal component to a bit by \(+1\mapsto0\), \(-1\mapsto1\). The resulting vector \(x_\epsilon\in\mathbb F_2^3\) always has odd coordinate sum:
\[
x_1+x_2+x_3=1.
\]
Therefore the four possible normal-bit vectors form the affine plane
\[
C=\{x\in\mathbb F_2^3:x_1+x_2+x_3=1\},
\]
while the three nonzero even-parity vectors form the linear plane with zero removed:
\[
L_0=\{x\ne0:x_1+x_2+x_3=0\}.
\]
In the standard vector model of the Fano plane, \(L_0\) is a Fano line and \(C\) is its complementary four-point cap. Thus the panel-normal sign relation itself selects the diagonal Fano line; no coordinate-axis choice is needed.

## Two tetrahedra, one normal cap

For either sign-parity class \(abc=+1\) or \(abc=-1\), the four vertices map bijectively to \(C\). Also
\[
n_{-\epsilon}=n_\epsilon,
\]
so global sign complement exchanges the two parity tetrahedra while preserving the Fano point. The two parity tetrahedra are two complementary sections of the same four-normal quotient.

Every pair of distinct cap points \(u,v\in C\) has \(u+v\in L_0\). For each of the three points in \(L_0\), exactly two tetrahedron edges complete to that point; those two edges are opposite. Hence the six tetrahedron edges are grouped into three opposite-edge pairs by the three diagonal Fano points.

## Exact equivariance

The 24 parity-preserving signed coordinate permutations are
\[
(g\epsilon)_i=s_i\epsilon_{\pi(i)},\qquad
\pi\in S_3,\quad s_i\in\{\pm1\},\quad s_1s_2s_3=+1.
\]
On normal signs they act by the same signed permutation. In bit coordinates, with \(t_i=0\) for \(s_i=+1\) and \(t_i=1\) for \(s_i=-1\), the induced action on the odd affine plane extends linearly to all of \(\mathbb F_2^3\):
\[
T_g(x)_i=x_{\pi(i)}+t_i(x_1+x_2+x_3).
\]
This is an invertible linear map. It preserves the even-parity plane and hence \(L_0\), and it preserves all seven Fano lines. The audit checks the direct normal-map identity, all 24 distinct matrices, and all \(24^2\) group-composition pairs. Its image is the order-24 stabilizer of \(L_0\), isomorphic to \(S_4\).

## Epistemic status

- **EXACT_COMBINATORIAL:** the normal sign formula forces the odd-parity cap and its complementary even-parity Fano line.
- **EXACT_COMBINATORIAL:** each parity tetrahedron maps bijectively to the same four normal points; complement exchanges the channels and fixes the Fano point.
- **EXACT_FINITE_CERTIFICATE:** the 24-element parity-preserving signed-coordinate group acts faithfully through the Fano-line stabilizer in \(GL(3,2)\).
- **EXACT_EDGE_COMPLETION:** the six tetrahedron edges form three opposite-edge pairs indexed by the three points on the normal-selected Fano line.
- **OPEN:** extension to the full independent \(GL(3,2)_L\times GL(3,2)_R\) action of Q6; a physical spinor or dynamical interpretation.

The exact sign formula comes from the ordered triangle normal used by the existing Jitterbug frame reconstruction. It is an exact combinatorial consequence of that frame convention, not a claim that the Fano plane is physically embedded in three-dimensional space.

## Reproduction

```bash
python -m unittest tests.test_t303e_fano_cap_intertwiner -v
python scripts/audit_t303e_fano_cap_intertwiner.py
```

The audit uses only the Python standard library. It enumerates the 168 elements of \(GL(3,2)\), the 24 signed-coordinate transformations, all seven Fano lines, and all 576 group-composition pairs.
