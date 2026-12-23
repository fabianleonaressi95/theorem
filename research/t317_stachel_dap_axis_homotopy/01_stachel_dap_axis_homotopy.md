# T317 — Exact Stachel DAP-axis homotopy

## Purpose

T315 established a combinatorial endpoint obstruction: the two (M_O) DAP axis pairs
cannot be identified with the repeated (M_T) pair by a permutation of the four
tetrahedral face-normal labels. It also isolated the necessary labelled endpoint map
(A\mapsto C), (D\mapsto B).

T317 asks a narrower, constructive question:

> Can the two DAP axis pairs themselves be moved continuously to the repeated target
> pair while preserving the angle inside each DAP?

The answer is **yes**. This is an exact axis-level construction, not yet a full linkage motion.

## Initial and target axis pairs

Use the four unoriented lines represented by
\[
A=(1,1,1),\quad B=(1,1,-1),\quad
C=(1,-1,1),\quad D=(1,-1,-1),
\]
with all vectors normalized by \(\sqrt3\).

The (M_O) pair multiset is
\[
\big\{\{A,B\},\{C,D\}\big\}.
\]
The (M_T) target is
\[
\big\{\{B,C\},\{B,C\}\big\}.
\]

Since the axes are unoriented lines, replacing a representative by its negative does
not change the axis.

## Explicit continuous path

Let \(\widehat A=A/\sqrt3\), and similarly for the other vectors. Define
\[
\widehat A(t)=
\operatorname{Rot}_{\widehat B}\!\left(-\frac{2\pi t}{3}\right)
\widehat A,
\qquad
\widehat D(t)=
\operatorname{Rot}_{\widehat C}\!\left(-\frac{2\pi t}{3}\right)
\widehat D,
\quad 0\le t\le1.
\]

The two DAP pairs along the path are
\[
\{\widehat A(t),\widehat B\},
\qquad
\{\widehat C,\widehat D(t)\}.
\]

Each is obtained by a rigid rotation of one axis about its partner axis. Therefore
the dot product inside each pair is constant:
\[
\widehat A(t)\cdot\widehat B
=\widehat C\cdot\widehat D(t)=\frac13.
\]
The unoriented acute angle in each DAP remains
\[
\arccos\frac13\approx70.528779^\circ.
\]

At the endpoint, Rodrigues' formula gives the exact identities
\[
\operatorname{Rot}_{\widehat B}\!\left(-\frac{2\pi}{3}\right)
\widehat A=-\widehat C,
\qquad
\operatorname{Rot}_{\widehat C}\!\left(-\frac{2\pi}{3}\right)
\widehat D=-\widehat B.
\]
Thus, as unoriented lines,
\[
\{\widehat A(1),\widehat B\}
=\{\widehat C,\widehat B\}
=\{\widehat C,\widehat D(1)\}.
\]
The two distinct (M_O) DAP pairs have continuously collapsed to two copies of
the same (M_T) pair.

## Exact endpoint certificate

For integer sign vectors, Rodrigues' formula at angle \(-2\pi/3\) reduces to
\[
\operatorname{Rot}_{B/\sqrt3}(-2\pi/3)(A/\sqrt3)
=\frac{-A+B-B\times A}{2\sqrt3}.
\]
Direct integer arithmetic gives
\[
-A+B-B\times A=-2C.
\]
Likewise,
\[
-D+C-C\times D=-2B.
\]
The audit script checks these integer identities exactly, without floating-point
geometry. Orthogonality of rotations proves preservation of the two within-pair
angles for every real \(t\).

## What this proves — and does not prove

**PROVED / EXACT_AXIS_LEVEL_CONSTRUCTION**
- A continuous path exists for the two unoriented DAP axis pairs.
- The internal angle of each DAP pair is preserved throughout.
- The endpoint is exactly the repeated (M_T) axis pair.
- The two labelled axis collapses required by T315 are realized by explicit
  \(-120^\circ\) rotations.

**OPEN**
- Whether the remaining body poses can be chosen continuously along this path.
- Whether all 24 revolute incidences remain compatible.
- Whether the 20-body linkage closes globally without additional collisions or
  singular constraints.
- The induced path in (SE(3)^{20}), and its (SU(2)) lift / global holonomy.

In particular, T317 does **not** overturn the T312 endpoint obstruction to identifying
the complete (M_O) and (M_T) endpoint poses by a rigid motion and body permutation.
It shows that the *local DAP-axis data* can nevertheless be connected through a
continuous axis-pair collapse.

## Reproducibility

Run:
```bash
python3 scripts/audits/t317_stachel_dap_axis_homotopy.py
```

The script uses only the Python standard library.
