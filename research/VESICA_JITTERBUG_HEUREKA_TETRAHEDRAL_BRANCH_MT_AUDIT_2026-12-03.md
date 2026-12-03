# Stachel's tetrahedral HEUREKA branch M_T: source audit and curvature implications

**Date:** 3 December 2026  
**Status:** literature audit plus analytical ideal-coordinate reconstruction implemented; full 20-body Jacobian and M_O/M_T labelled-state tangent comparison remain open.  
**Baseline:** stacked on the finite-transport audit branch (PR #711); no changes to the existing M_O calculations.

## 1. Primary source

H. Stachel, “The HEUREKA-Polyhedron,” *Colloquia Mathematica Societatis János Bolyai* 63, *Intuitive Geometry* (Szeged, 1991; published 1994), pp. 447–459. [Author-hosted PDF](https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf).

The relevant material is on pp. 455–456, Fig. 7 and Fig. 8 (PDF pages 9–10). The paper distinguishes:
- the octahedral one-parameter motion M_O, p. 448 onward;
- a separate tetrahedral one-parameter motion M_T, introduced by the second algebraic solution on p. 456.

This is not a reinterpretation of M_O with a different parameter. The underlying reference polyhedron and the face-plane incidence pattern change.

## 2. What the second algebraic solution says

In the spherical-framework argument, Stachel obtains two alternatives. The first gives the octahedral arrangement. The second is written (p. 456) as

\[
a_2=-(a_1-d)=-b_1,\qquad b_2=a_2-d=-a_1.
\]

Stachel identifies this second solution with M_T. In this case the opposite face-plane pairs

\[
(c_1,c_8),\ (c_2,c_7),\ (c_3,c_6),\ (c_4,c_5)
\]

coincide pairwise and form the four planes of a regular tetrahedron T. The dihedral angle of T is

\[
\pi-\varphi = 70.5288\ldots^\circ,
\]

where \(\varphi\) is the HEUREKA panel dihedral angle used earlier in the paper.

The special DAP-sector joints remain compatible only with the alternating orientation convention stated by Stachel: normals to \(c_1,c_3,c_5,c_7\) point outward from T, while those to \(c_2,c_4,c_6,c_8\) point oppositely. This orientation data is part of the labelled mechanism state; coincident unoriented planes alone are not enough to identify a configuration.

## 3. Geometric description of M_T

Stachel defines M_T by inscribing a **symmetric pair of regular triangles in each face of T**. The resulting eight triangles form the HEUREKA polyhedron.

The source gives three landmark configurations:
- \(r=0\): a twofold-covered regular tetrahedron, with fourfold edges;
- \(r=1:2\): the vertices of H divide the tetrahedron edges into three equal spaces and form a truncated tetrahedron;
- \(r=1:1\): an octahedron, with a twofold covering of half its faces and twofold edges.

Here \(r\) is Stachel's edge-division ratio in the M_T construction. It must not be silently identified with the octahedral branch parameter \(t\) used in M_O. The coordinate rule can be made explicit. Choose a regular tetrahedron with vertices
\[
v_0=(1,1,1),\ v_1=(1,-1,-1),\
v_2=(-1,1,-1),\ v_3=(-1,-1,1),
\]
scaled so its edge length is one. Order each face cyclically with its outward normal. If that face is \((i_0,i_1,i_2)\), its panel with directed fraction \(s\) has vertices
\[
p_k(s)=(1-s)v_{i_k}+s v_{i_{k+1}},\qquad k\pmod 3,
\]
where \(s=\lambda\) or \(1-\lambda\), and \(0<\lambda<1/2\). Both are equilateral, with unscaled side
\[
L(\lambda)=\sqrt{3\lambda^2-3\lambda+1}.
\]
Dilating by \(1/L(\lambda)\) gives unit panel side. Since adjacent outward-oriented tetrahedron faces traverse their common edge in opposite directions, the \(s=\lambda\) point on one face coincides with the \(s=1-\lambda\) point on the other. Thus the 24 panel-vertex incidences pair into 12 distinct shared points, two on each of the six tetrahedron edges.

The branch ratio is \(r=\lambda:(1-\lambda)\). In particular \(r=1:2\) means \(\lambda=1/3\). The implementation is scripts/audit_vesica_jitterbug_stachel_mt_reconstruction.py; it constructs all eight panels, all twelve shared points, and the 24 oriented hinge-axis lines. The alternating sign on the two complementary panel families implements Stachel's required normal convention. At interior samples it checks unit panel edges, exactly two panel incidences per DAP point, and the constant oriented axis angle \(\arccos(1/3)=70.5288\ldots^\circ\).

The three landmark vertex multiplicities are also checked directly:
- \(\lambda=0\): 4 unique tetrahedron vertices, each occurring six times among the 24 panel-vertex incidences (twofold-covered tetrahedron faces and fourfold edges);
- \(\lambda=1/3\): 12 unique vertices, each occurring twice (truncated-tetrahedron vertex set);
- \(\lambda=1/2\): 6 unique edge midpoints, each occurring four times (octahedron with half its faces doubly covered).

The endpoints \(\lambda=0,1/2\) are singular labelled-panel configurations: the complementary panels coincide there. The regular coordinate/Jacobian audit therefore samples only \(0<\lambda<1/2\).

## 4. Consequence for the configuration-space dimension

Stachel explicitly calls M_T a one-parametric motion. Therefore, after quotienting global rigid motions, the source-supported dimensions are

\[
\dim M_O=1,\qquad \dim M_T=1.
\]

Neither branch separately supplies two independent tangent directions. In particular,

\[
\iota_{M_O}^{*}\Omega=0,\qquad
\iota_{M_T}^{*}\Omega=0
\]

for every curvature two-form \(\Omega\) on a larger configuration base, simply because the pullback of a 2-form to a one-dimensional manifold vanishes.

There is, however, a meaningful question at the octahedral landmark: M_O and M_T both contain an octahedral geometric configuration. This gives a **candidate branch junction in the unlabelled geometric image**. It does *not* yet prove that the two branches meet at the same point of the fully labelled configuration space:
- panel labels and their cyclic vertex order must agree;
- the twelve DAP-sector assignments must agree;
- the alternating oriented hinge-axis convention on M_T must match the M_O joint state;
- the two branch tangent vectors must be compared after removing the same six global SE(3) modes.

If all these conditions hold, the two branch tangents might be independent at a singular/junction configuration. Even then, two intersecting curves do not by themselves establish a smooth two-dimensional admissible configuration surface or a nontrivial curvature loop. One must construct an admissible 2D neighbourhood or a verified closed path assembled from allowed mechanism motions, and specify the connection whose holonomy is measured.

Stachel's p. 458, Case 3, separately notes a two-parametric motion of the *spherical graph* in a degenerate case, but says that no corresponding motion of the HEUREKA polyhedron had been found. This graph-level freedom must not be promoted to a two-DOF mechanical motion.

## 5. Implementation and next mechanical gate

**Completed in this branch:**
1. Explicit regular-tetrahedron coordinates and outward face ordering.
2. Closed-form coordinates for the two complementary equilateral panels on each face.
3. Pairing of all 24 panel-vertex incidences into 12 shared DAP points, with two points on each tetrahedron edge.
4. Alternating oriented normals and the 24 ideal hinge-axis directions.
5. Five interior-parameter identity checks, plus exact multiplicity checks at the three Stachel landmarks.
6. Unit-test coverage and a CI workflow step for the new reconstruction.

The code does **not** yet instantiate the 20 rigid bodies and 24 revolute-joint constraints for M_T. That is the next stage:

1. Build the M_T body poses and local hinge data using the same body ordering and twist convention as scripts/audit_vesica_jitterbug_revolute_jacobian.py.
2. Assemble the 120-by-120 constraint Jacobian at interior M_T samples; test rank, nullity, and the analytic branch tangent.
3. Approach the singular octahedral endpoint from both branches. Reconcile panel labels, cyclic vertex order, DAP assignments, and oriented axes before comparing tangent vectors.
4. Project out the same six global SE(3) modes and compute the rank of the span of the M_O and M_T non-rigid tangents.
5. Test whether a branch switch is mechanically admissible and whether the local configuration set is a genuine two-dimensional neighbourhood rather than two curves meeting at a singular point.
6. Only after a 2D admissible family or a verified closed mechanical loop is established, define a connection and calculate its holonomy/curvature.

The coordinate reconstruction is analytically specified and numerically identity-checked. No M_T Jacobian rank, tangent independence, smooth 2D configuration surface, or mechanical curvature is claimed.

## 6. Epistemic ledger

| Claim | Status |
|---|---|
| M_T is a separate one-parameter HEUREKA motion | **LITERATURE-SUPPORTED** (Stachel, pp. 455–456) |
| Opposite panel planes pair into the four planes of a regular tetrahedron | **LITERATURE-SUPPORTED** |
| Alternating normal orientation is required for DAP compatibility | **LITERATURE-SUPPORTED** |
| The r=0, 1:2 and 1:1 landmark descriptions | **LITERATURE-SUPPORTED; VERTEX MULTIPLICITIES NUMERICALLY CHECKED** |
| Eight M_T panel coordinates and twelve DAP shared points for 0<lambda<1/2 | **ANALYTICALLY RECONSTRUCTED; NUMERICALLY VERIFIED** |
| Unit panel edges and Stachel's oriented DAP angle across five interior samples | **NUMERICALLY VERIFIED** |
| M_T has one internal degree of freedom on its regular branch | **LITERATURE-SUPPORTED** as Stachel's one-parameter motion; full Jacobian verification pending |
| M_O and M_T meet at the same fully labelled mechanism state | **OPEN** |
| Their tangent vectors are independent at the common endpoint | **OPEN** |
| Their union forms a smooth 2D admissible configuration surface | **NOT ESTABLISHED** |
| M_T supplies nonzero mechanical curvature | **NOT ESTABLISHED** |

## References

1. H. Stachel, “The HEUREKA-Polyhedron,” *Colloquia Mathematica Societatis János Bolyai* 63 (1991; publ. 1994), 447–459, especially pp. 455–458, Figs. 7–8. [PDF](https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf).
2. H. F. Verheyen, “The complete set of Jitterbug transformers and the analysis of their motion,” *Computers & Mathematics with Applications* 17 (1989), 203–250. Cited by Stachel as the earlier recognition of the tetrahedral Jitterbug motion.
