# T326 — Kristall–Argentea angle compatibility against the Stachel linkage

**Status:** exact comparison of the proposed silver-angle chain with the already certified Stachel DAP geometry. This is a compatibility audit, not a claim of a new finite-motion branch.

## 1. Why this audit is necessary

The local identity
\[
\tan(22.5^\circ)=\sqrt2-1=(1+\sqrt2)^{-1}
\]
is exact. However, the actual Stachel mechanism data already present in T323–T325 and T317 impose a different exact angle on each DAP axis pair. We must compare these quantities before identifying the Argentea ratio with a mechanical degree of freedom.

## 2. Exact Stachel DAP angle

The exact T323 tetrahedral-branch certificate records two unit DAP axis directions with oriented dot product
\[
u\cdot v=\frac13.
\]
The unoriented acute angle \(\alpha\) between their axis lines therefore satisfies
\[
\boxed{\cos\alpha=\frac13}.
\]
Using the half-angle identity,
\[
\tan^2\frac\alpha2
=\frac{1-\cos\alpha}{1+\cos\alpha}
=\frac{1-1/3}{1+1/3}
=\frac12,
\]
hence
\[
\boxed{\tan\frac\alpha2=\frac1{\sqrt2}},
\qquad
\frac\alpha2=\arctan\frac1{\sqrt2}.
\]
This is not \(22.5^\circ\): equality would require
\[
\frac1{\sqrt2}=\sqrt2-1,
\]
which is false (squaring or rearranging gives \(1=2-\sqrt2\), hence \(\sqrt2=1\)).

Consequently the Stachel DAP pair angle is not the 45°/22.5° silver-angle pair. The exact local DAP geometry belongs to a different algebraic angle relation.

## 3. What T317 actually transports

T317 constructs a continuous exact homotopy of the two unoriented DAP axis pairs:
\[
A(t)=\operatorname{Rot}_{B/\sqrt3}(-2\pi t/3)A/\sqrt3,
\qquad
D(t)=\operatorname{Rot}_{C/\sqrt3}(-2\pi t/3)D/\sqrt3.
\]
The invariant pairwise dot products remain \(1/3\), and at the endpoint both pairs collapse to the same unoriented pair \(\{B,C\}\).

This is an exact axis-pair homotopy. It does not by itself transport all 20 rigid bodies or satisfy all 24 revolute constraints simultaneously. T312/T315 also record the endpoint multiplicity obstruction for the complete labelled assembly.

## 4. The three angle systems must remain distinct

| Geometric object | Exact relation | Status |
|---|---|---|
| Silver half-angle | \(\tan 22.5^\circ=\sqrt2-1\) | EXACT |
| Right-isosceles Kristall triangle | side ratio \(1:1:\sqrt2\), angles 45°,45°,90° | EXACT |
| Stachel DAP axis pair | \(u\cdot v=1/3\), \(\tan(\alpha/2)=1/\sqrt2\) | EXACT |

The shared appearance of \(\sqrt2\) is not sufficient to identify the angles or their mechanical roles. In particular, \(1/\sqrt2\ne\sqrt2-1\).

## 5. Consequence for the Kristall–Argentea programme

The 22.5°–45°–90° chain can be used as a separate local geometric construction. To make it part of the Stachel/Kristall linkage, a future model must identify an actual panel edge, hinge axis, diagonal, or body-frame coordinate whose constraint equations force the silver ratio. No such identification follows from the present DAP dot-product certificate.

A valid next kinematic theorem must use the frozen nonlinear constraint map
\[
F:SE(3)^{20}\to\mathbb R^{120}
\]
from T323 and explicitly define a candidate scalar observable \(s(q)\) from the body poses. It must then prove from \(F(q)=0\), not by assigning it, an identity such as
\[
s(q)^2-2s(q)-1=0
\]
(or the reciprocal polynomial for \(s=\sqrt2-1\)) along the proposed branch. The candidate must be invariant under global rigid-motion gauge and under the permitted panel/DAP relabellings.

Only after that derivation should one compute the exact or rigorously certified Jacobian rank, construct a finite pose path, and test all 24 revolute incidences and endpoint closure.

## 6. Dependency and epistemic boundary

This audit is based on the already merged T317 axis-pair homotopy, T323 frozen nonlinear constraint model, T324 tetrahedral-branch lift, and T325 sampled branch trace.

- **EXACT:** silver half-angle identity.
- **EXACT:** Stachel DAP axis-pair dot product and its half-angle tangent.
- **EXACT:** T317 endpoint identities for the two DAP axis pairs.
- **OPEN:** a gauge-invariant silver-ratio observable derived from the full mechanism constraints.
- **OPEN:** a new singular-stratum continuation connecting the complete M_O and M_T body-pose families.
- **OPEN:** global closure and complete 20-body monodromy.

No numerical coincidence is promoted to a theorem, and no global kinematic connection is claimed.
