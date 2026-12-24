# T327 — Exact DAP half-angle invariant and silver-ratio exclusion

**Status:** EXACT_GEOMETRIC_IDENTITY; EXACT_OBSTRUCTION_TO_THE_NAIVE_SILVER_IDENTIFICATION.

## Question

Can the silver quantity
\[
\delta=1+\sqrt2,\qquad \delta^2-2\delta-1=0,
\]
be identified with the half-angle scalar of an individual DAP in the Stachel tetrahedral branch \(M_T\)?

The answer is no. The actual DAP geometry fixes a different algebraic number.

## Exact DAP calculation

The exact finite-motion construction gives two unit DAP axis directions \(u,v\) with
\[
u\cdot v=\frac13.
\]
Let \(\alpha\in(0,\pi/2)\) be the acute angle between their unoriented axis lines. Then
\[
\cos\alpha=\frac13.
\]
The half-angle identity gives
\[
\tan^2\frac{\alpha}{2}
=\frac{1-\cos\alpha}{1+\cos\alpha}
=\frac{1-\frac13}{1+\frac13}
=\frac12.
\]
Consequently,
\[
\boxed{\tan\frac{\alpha}{2}=\frac1{\sqrt2}},
\qquad
\boxed{\cot\frac{\alpha}{2}=\sqrt2}.
\]
These values are constant along the \(M_T\) family because the DAP axis dot product is constant.

## Exact exclusion of the silver scalar

The positive silver root is \(\delta=1+\sqrt2\). Neither natural DAP half-angle scalar equals it:
\[
\frac1{\sqrt2}\ne1+\sqrt2,\qquad
\sqrt2\ne1+\sqrt2.
\]
More strongly, the silver polynomial evaluated at the DAP tangent is
\[
P\!\left(\tan\frac\alpha2\right)
=\frac12-\sqrt2-1
=-\sqrt2-\frac12\ne0,
\]
and at the cotangent it is
\[
P\!\left(\cot\frac\alpha2\right)
=2-2\sqrt2-1
=1-2\sqrt2\ne0,
\]
where \(P(x)=x^2-2x-1\).

Thus the silver ratio cannot be obtained by simply relabelling the half-angle tangent or cotangent of one DAP.

## Relation to the 22.5-degree construction

The separate silver-angle identity is
\[
\tan22.5^\circ=\sqrt2-1=\frac1{1+\sqrt2}.
\]
It is not the DAP half-angle tangent \(1/\sqrt2\). The two constructions are exactly compatible as separate geometric facts, but no equality between their defining angles follows.

## What remains possible

A silver quantity could still arise from a different gauge-invariant observable involving several body poses, multiple hinges, or a global closure condition. To establish that, one must:

1. define the observable directly from the 20 body poses in the frozen \(F:SE(3)^{20}\to\mathbb R^{120}\) model;
2. prove invariance under the global \(SE(3)\) action and under admissible body-frame changes;
3. derive its polynomial from the 24 revolute constraints, rather than impose the polynomial as a definition;
4. verify the relation on a nontrivial interval of an actual finite-motion branch.

The centroid-distance invariant already recorded for \(M_T\),
\[
d(r)^2=\frac{1}{9(3r^2-3r+1)},
\]
is parameter-dependent and therefore is not itself a constant silver scalar.

## Epistemic boundary

This note proves an exact exclusion for the most immediate candidate: the individual DAP half-angle tangent/cotangent. It does **not** prove that no other global or multi-hinge silver invariant exists. It does not construct an \(M_O\)-to-\(M_T\) path and does not complete the global kinematics.

**Conclusion:** the silver-angle chain and the Stachel DAP angle are distinct exact structures. Any proposed bridge must be a new, explicitly defined global invariant derived from the full linkage equations.
