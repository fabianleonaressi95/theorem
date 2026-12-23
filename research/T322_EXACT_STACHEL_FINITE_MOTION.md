# T322 — Exact finite-motion certificate for the Stachel HEUREKA branch M_O

**Status: EXACT_CERTIFICATE.** This audit upgrades the sampled instantaneous-Jacobian evidence to an exact finite one-parameter family for the ideal octahedral Stachel construction.

## Statement

For every real parameter \(0<t<1\), the Stachel reconstruction gives a simultaneous configuration of the ideal linkage consisting of 8 rigid triangular panel bodies, 12 rigid binary DAP bodies, and 24 revolute joints. The family is nonconstant modulo global \(SE(3)\).

This is a finite-motion existence result for the \(M_O\) branch. It is not a classification of all configurations or a statement about the separate tetrahedral branch \(M_T\).

## Exact certificate

Set
\[
q(t)=3t^2-3t+1,\qquad s(t)=\sqrt{q(t)}.
\]
The three vertices of a panel with face signs \((s_x,s_y,s_z)\in\{\pm1\}^3\) are the three octahedral-edge division points, scaled by \(1/s(t)\), as in the analytical Stachel reconstruction.

The symbolic audit verifies, identically in \(t\):

1. Every one of the eight triangular panels has all three squared edge lengths exactly \(1\). Hence each panel is a rigid equilateral triangle throughout the family.
2. The oriented panel normal is exactly
   \[
   n_{(s_x,s_y,s_z)}=(s_x,s_y,s_z)/\sqrt3.
   \]
3. At each of the twelve octahedral edges, the two incident panel-normal axes intersect at their common edge-division point. Their oriented dot product is exactly \(-1/3\), so the acute angle between the unoriented revolute axis lines is the fixed angle \(\arccos(1/3)\).
4. Each panel carries three parallel revolute axes through its three vertices. Since the panel is an equilateral unit triangle, their pairwise separations are all exactly one. This is a fixed local attachment geometry for each ternary panel body.
5. Each binary DAP body is specified by its two intersecting axis lines and their fixed included angle. Thus its local attachment geometry is fixed as well.

These local rigid-body invariants make the entire set of 24 revolute incidences simultaneously realizable at every \(t\in(0,1)\). This is an exact finite-pose construction, not an inference from the Jacobian nullity.

## The motion is genuinely nontrivial

The centroids of the opposite panels \((1,1,1)\) and \((-1,-1,-1)\) have squared separation
\[
d(t)^2=\frac{2}{3(3t^2-3t+1)}.
\]
Its derivative is not identically zero. Since a global rigid motion preserves this distance, the family is not merely a global \(SE(3)\) motion or a reparametrization of a single pose.

## Reproduction

```bash
python3 -m pip install sympy
python3 scripts/audits/t322_exact_stachel_finite_motion.py
```

The script performs exact symbolic simplification; no floating-point sampling is used.

## Epistemic boundary

- **EXACT_CERTIFICATE:** existence of the nonconstant finite one-parameter ideal \(M_O\) configuration family on \(0<t<1\).
- **NUMERIC (prior audits):** the 120-by-120 revolute Jacobian has rank 113 at five sampled parameters, with one internal infinitesimal DOF after quotienting global \(SE(3)\).
- **OPEN:** classification of the full configuration space; exact endpoint/singularity analysis; the separate \(M_T\) branch; physical CAD tolerances, collisions, actuation, loads, and dynamics; any identification with a Cartan connection or nonzero holonomy.

The result closes the finite-motion existence gap for the ideal \(M_O\) branch, but not every question associated with the physical HEUREKA mechanism.
