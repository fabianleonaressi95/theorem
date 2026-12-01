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


## Recorded finite numerical results

All four convex hulls are closed triangulated polyhedral 2-spheres (`V-E+F=2)); all shell vertices are hull vertices. Areas and areal radii are strictly increasing:

| Shell | Vertices | Triangles | Area | Discrete areal radius |
|---:|---:|---:|---:|---:|
| 0 | 12 | 20 | 1.828574690859 | 0.381462121883 |
| 1 | 20 | 36 | 4.359255168032 | 0.588980902997 |
| 2 | 20 | 36 | 11.412678195542 | 0.952991119774 |
| 3 | 12 | 20 | 12.533237384052 | 0.998680800510 |

All lengths and areas are in uncalibrated T163 spatial coordinate units and their squares. The areal radii are therefore discrete geometric observables, not yet physical radii.

**Non-nesting is a real result.** Shell 0 lies inside shell 1 (maximum outer-halfspace violation (-0.0746512492)); shell 1 lies inside shell 2 ((-0.3162277660)); but shell 2 is **not** contained in shell 3 (positive violation (+0.1326479105)). The four convex hulls must therefore not be treated as a family of concentric nested spheres. In particular, the outermost 12-vertex hull does not enclose the preceding 20-vertex hull, despite its larger total area.

The nearest-shell assignment of square-face centroids yields Cartan face-bin counts `[90, 60, 90, 0]`. Thus no Q6 square-face centroid falls into the outermost vertex-shell bin under this declared nearest-radius rule; its Cartan multipoles are undefined, not zero. The first three bins have finite trace-defect and signed torsion-square dipole/quadrupole diagnostics in the JSON artifact.

Under random local (SL(2,\mathbb C)) gauge transformations, the maximum residuals are (1.69\times10^{-14}) for the face holonomy trace defect and (5.44\times10^{-13}) for the transported torsion Minkowski square.

The full machine-readable output, including triangulations, nesting violations and all multipole tensors, is committed at `results/json/q6_discrete_areal_surfaces_cartan_multipoles_2026-11-30.json`. The focused workflow passed: [run 46473367040](https://github.com/fabianleonaressi95/theorem/actions/runs/46473367040).
