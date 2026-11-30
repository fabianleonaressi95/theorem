# Q6 discrete areal surfaces and Cartan multipoles

**Status:** \`NUMERICALLY_VERIFIED_FINITE_FIXED_SLICE_CONSTRUCTION\`.

## Definition

The existing T163/T169 coordinates are reused. The four vertex shells are not redefined. For each shell \(S_k\), form the convex polyhedron
\[
P_k=\operatorname{conv}\{(x_q,y_q,z_q):q\in S_k\}.
\]
Triangulate its boundary using a convex-hull triangulation. For each boundary triangle with vertices \(a,b,c\), compute
\[
A_\triangle=\frac12\|(b-a)\times(c-a)\|_2,\qquad
A_k=\sum_{\triangle\subset\partial P_k}A_\triangle,
\]
and define the discrete areal radius
\[
r_{A,k}=\sqrt{\frac{A_k}{4\pi}}.
\]
The edge/chord vectors are endpoint differences of T163 spatial coordinates; since the coframe is the exact coordinate difference, these are also path integrals of that coframe. Units remain the uncalibrated T163 coordinate units.

## Cartan observables

For each of the 240 Q6 square faces, the audit computes the Lorentz holonomy \(H_f\), its conjugacy-invariant trace defect \(4-\operatorname{tr}H_f\), and the transported torsion vector \(\tau_f\) with signed Minkowski square \(\tau_f^T\eta\tau_f\). Each face is assigned to the nearest vertex-shell radius using its spatial centroid. For each bin, weighted dipole and symmetric trace-free quadrupole moments are reported for both observables. This nearest-shell rule is an explicit diagnostic convention, not a canonical radial foliation.

A random local \(SL(2,\mathbb C)\) gauge transformation independently checks invariance of the face holonomy trace and the Minkowski torsion square. The convex-hull areas themselves are defined in the preferred global T163 spatial slice; arbitrary local boosts are not claimed to preserve this fixed-slice Euclidean metric.

## Topological and geometric checks

The audit records, per shell, the number of hull vertices, edges and triangles, Euler characteristic, total area and areal radius. It measures whether successive hulls are nested and whether areas and areal radii increase. Non-nesting is retained as a geometric result; it is not repaired by redefining the shells. Thus four increasing areal radii do not by themselves establish four concentric nested surfaces.

## Interpretation boundary

These are closed convex-hull surfaces of finite point sets in a preferred spatial slice. The hulls need not be mutually nested (the audit records each containment violation), so they must not be interpreted as concentric radial shells. They are not yet dynamical level sets of a radial field, nor are they proven to approximate round spheres. The area radius is a finite discrete geometric observable, not a Schwarzschild areal coordinate derived from field equations. The T163 branched carrier/T166 manifold obstruction, lapse and mass derivation, continuum convergence, Schwarzschild matching and Kruskal extension remain open.

## Reproduction

Run the focused tests and audit through the Q6 face-cochain GitHub Actions workflow. SciPy is used only for the convex-hull triangulation; all metric areas and multipoles are calculated explicitly from NumPy arrays.
