# GEOM-NARESSI-06D — Orientation transport and boundary chirotope

**Status:** PROVED (for the stated coordinate conventions); **OPEN** (for a preferred physical E–N–Z interpretation).

## 1. Scope and conventions

Work in oriented homogeneous coordinates ([A:B:Y:W]) on \\(\\mathbb{RP}^3\\), with
\\[
F_u(A,B,Y,W)=A^2-B^2-Y^2-uW^2,
\\qquad Q_u=\\{F_u=0\\}.
\\]
The fixed boundary conic is
\\[
C=Q_u\\cap\\{W=0\\}:\\quad A^2-B^2-Y^2=0.
\\]
The ambient orientation is the one induced by the ordered basis \\( (A,B,Y,W) \\) of \\(\\mathbb R^4\\). This convention matters: reversing the ambient orientation reverses every induced fibre orientation.

The results below concern the smooth fibres (u\\ne0). At (u=0), (Q_0) is singular at \\(P_0=[0:0:0:1]\\), so there is no smooth hypersurface orientation there.

## 2. Canonical coorientation from the defining quadratic

The quadratic form (F_u) is homogeneous of degree two. Under a change of homogeneous representative (z\\mapsto\\lambda z), its value scales by \\(\\lambda^2>0\\). Thus its sign is well-defined on projective points, and the two open sets \\(F_u>0\\) and \\(F_u<0\\) are globally defined.

At a smooth point of (Q_u), the differential of a local representative of (F_u) is nonzero in the normal direction. Because the transition factor between representatives is positive ((\\lambda^2\\)), the positive-normal coorientation determined by increasing (F_u) is well-defined. Together with the fixed ambient orientation, it induces an orientation on each smooth (Q_u).

This is a coordinate-convention-dependent orientation, not an orientation invariant under arbitrary projective transformations: a transformation that reverses the chosen ambient orientation reverses the induced surface orientation.

## 3. Transport on the two regular parameter intervals

For every (u\\ne0), the gradient of (F_u) has no projective zero on (Q_u). Hence the total family restricted to either parameter interval
\\[
(-\\infty,0) \\quad\\text{or}\\quad (0,\\infty)
\\]
is a smooth proper submersion over compact subintervals. Ehresmann's theorem gives smooth local triviality; the coorientation above gives a continuously varying orientation of the fibres.

There is no smooth oriented transport through (u=0): the central fibre is singular, and the real fibre topology changes from a torus for (u<0) to a sphere for (u>0). In particular, no global smooth trivialization over an interval containing zero exists.

**Important:** this proves existence of orientation transport separately on each side. It does not produce a canonical identification of points or tangent frames between the torus and sphere.

## 4. What the fixed conic remembers

On (C), the equation and its projective embedding are independent of (u). Therefore, for any fixed finite configuration of points on (C), all projective incidence data are exactly constant in (u): collinearity, intersections of chords, Pascal's line, and the dual Brianchon concurrence.

For a chosen ordered list of nonzero homogeneous representatives (p_iin\\mathbb R^3) in the boundary plane, define
\\[
\\chi(i,j,k)=\\operatorname{sgn}\\det(p_i,p_j,p_k).
\\]
With those representatives and the fixed ordered boundary coordinates \\( (A,B,Y) \\), this chirotope is exactly independent of (u). It is not, however, an intrinsic sign attached to projective points alone: independently replacing (p_i) by \\(\\lambda_i p_i\\) multiplies the determinant by \\(\\lambda_i\\lambda_j\\lambda_k\\). A projective point has no preferred sign of representative. Thus the exact invariant is the determinant value for a fixed lift convention, or its sign modulo the corresponding representative-sign changes.

A simultaneous replacement of all three representatives by their negatives reverses the determinant sign. This is the global sheet exchange from dossier 06B; it leaves projective incidences unchanged.

## 5. The curve's orientation versus a side label

The conic (C) is a smooth embedded circle in every regular fibre, but its *separating character* depends on the sign of (u):

- If (u>0), (Q_u(\\mathbb R)\\cong S^2), and (C) is an equator. It separates the sphere into two disks. In the normalization (A=1), the sign of (W) labels the two sides. The induced boundary orientations of the two closed disks are opposite.
- If (u<0), (Q_u(\\mathbb R)\\cong T^2), and (C) is non-separating. Its complement is connected. There is no global two-sided region label on the torus supplied by the sign of (W), since homogeneous coordinate signs are not projectively defined and no global normalization (A=1) exists.

An orientation of the circle (C) can be chosen independently (for example by choosing a direction of its rational parameter). A coorientation of (C) inside an oriented surface then determines that circle orientation, but reversing the coorientation reverses it. Neither the bare projective conic nor Pascal/Brianchon incidence selects a preferred direction. Therefore do not identify the two sides with positive/negative energy, past/future, or left/right eye without an additional E–N–Z convention.

## 6. Conclusions and epistemic ledger

1. **PROVED:** The defining equation and fixed ambient orientation induce a continuous orientation on every smooth fibre (u\\ne0), separately on the two regular parameter intervals.
2. **PROVED:** The boundary conic and its projective incidence configuration are exactly fixed in (u).
3. **PROVED with lift convention:** The boundary chirotope is constant in (u) for fixed ordered homogeneous representatives; it is not an absolute sign invariant of un-oriented projective points.
4. **PROVED:** (C) separates (Q_u(\\mathbb R)) for (u>0) and is non-separating for (u<0).
5. **OPEN:** A physically preferred E–N–Z orientation, a semantic assignment of the two sides, and a canonical identification of tangent frames across the singular parameter.

The key distinction is therefore: **the projective boundary incidence survives the transition exactly, while the global side structure does not.**