# T334 — Radical candidate and conditional separation certificate

## Objective

T333 freezes one labelled entry of the global point-distance matrix and
tracks it on 101 points of the physical parameter interval. Its CI output
suggests the exact candidate

\[
d_{MT}(r)=\frac{r}{\sqrt{q(r)}},\qquad q(r)=3r^2-3r+1.
\]

The fixed reference entry on \(M_O\) is \(\sqrt3\).

## Numerical identification

T334 reruns T333 and compares all 101 geometric values with the candidate.
The audit records the maximum floating-point residual. This is a numerical
identification only: it is not used as a proof of the geometric formula.

## Exact calculus, conditional on the formula

Complete the square:
\[
q(r)=3\left(r-\frac12\right)^2+\frac14>0.
\]
For \(f(r)=r q(r)^{-1/2}\),
\[
f'(r)=\frac{q(r)-\frac r2q'(r)}{q(r)^{3/2}}
=\frac{2-3r}{2q(r)^{3/2}}.
\]
On \([0,1/2]\), the numerator satisfies \(2-3r\ge1/2>0\).
Thus \(f\) is increasing, with \(f(0)=0\) and \(f(1/2)=1\).
Consequently, if the geometric witness is exactly \(f(r)\), then
\[
\sqrt3-f(r)\ge\sqrt3-1>0.
\]
This gives a continuous separation bound, stronger than a finite-grid
minimum, **conditional on the geometric identity**.

## Epistemic status

- NUMERIC: the frozen T333 geometric entry agrees with the radical candidate
  on the 101-point grid, to floating-point precision.
- EXACT: positivity of \(q\), monotonicity of the candidate, and the
  conditional lower bound \(\sqrt3-1\).
- OPEN: prove directly from the labelled T312/T324 coordinates that the
  selected geometric hinge-point distance equals \(r/\sqrt{q(r)}\) for
  every \(r\in(0,1/2)\), independently of Kabsch/SVD alignment.
- OPEN: global component connectivity and a finite 20-body/24-hinge motion.

No Lean is used. This is an analytic reduction, not a proof of an
\(M_O\)-to-\(M_T\) kinematic path.
