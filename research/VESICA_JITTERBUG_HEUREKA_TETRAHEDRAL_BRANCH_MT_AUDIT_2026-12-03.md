# Stachel's tetrahedral HEUREKA branch M_T: source audit and curvature implications

**Date:** 3 December 2026  
**Status:** literature reconstruction completed; full labelled-body coordinate reconstruction and Jacobian audit remain open.  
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

Here \(r\) is Stachel's edge-division ratio in the M_T construction. It must not be silently identified with the octahedral branch parameter \(t\) used in M_O. The paper's text and Fig. 8 establish the landmarks and the one-parameter character, but do not provide a ready-to-use labelled 3D coordinate table for all eight panels and twelve DAP sectors. That table still has to be reconstructed.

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

## 5. Implementation gate: what must be built next

The next implementation is deliberately gated on a labelled geometric reconstruction.

1. Choose a regular tetrahedron with explicit vertex and face labels and a fixed handedness.
2. Construct, on each of its four faces, the two symmetric inscribed equilateral triangles using a single globally consistent edge-fraction convention. Derive the panel coordinates as functions of Stachel's \(r\), not by fitting samples.
3. Identify the twelve shared vertices and their panel incidence. Verify that every DAP sector joins exactly the intended pair of panel-normal axes, with Stachel's alternating orientation.
4. Normalize panel side lengths and verify the source landmarks \(r=0\), \(r=1:2\), and \(r=1:1\), including the octahedral endpoint and its double-cover multiplicities.
5. Assemble the same 20-body / 24-revolute-joint constraint map used for M_O. Compute the Jacobian rank and nullspace at interior M_T samples and at the octahedral endpoint.
6. At the endpoint, compare the M_O and M_T non-rigid tangent vectors in the common labelled-body coordinates. Report the rank of their span after quotienting SE(3), and test whether a branch switch is actually admissible.
7. Only if a two-dimensional admissible family or a verified closed mechanical loop is established, introduce a connection and calculate its holonomy/curvature.

No M_T coordinates, Jacobian ranks, or branch-tangent independence are claimed by this document.

## 6. Epistemic ledger

| Claim | Status |
|---|---|
| M_T is a separate one-parameter HEUREKA motion | **LITERATURE-SUPPORTED** (Stachel, pp. 455–456) |
| Opposite panel planes pair into the four planes of a regular tetrahedron | **LITERATURE-SUPPORTED** |
| Alternating normal orientation is required for DAP compatibility | **LITERATURE-SUPPORTED** |
| The r=0, 1:2 and 1:1 landmark descriptions | **LITERATURE-SUPPORTED** |
| M_T has one internal degree of freedom on its regular branch | **LITERATURE-SUPPORTED** as Stachel's one-parameter motion; full Jacobian verification pending |
| M_O and M_T meet at the same fully labelled mechanism state | **OPEN** |
| Their tangent vectors are independent at the common endpoint | **OPEN** |
| Their union forms a smooth 2D admissible configuration surface | **NOT ESTABLISHED** |
| M_T supplies nonzero mechanical curvature | **NOT ESTABLISHED** |

## References

1. H. Stachel, “The HEUREKA-Polyhedron,” *Colloquia Mathematica Societatis János Bolyai* 63 (1991; publ. 1994), 447–459, especially pp. 455–458, Figs. 7–8. [PDF](https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf).
2. H. F. Verheyen, “The complete set of Jitterbug transformers and the analysis of their motion,” *Computers & Mathematics with Applications* 17 (1989), 203–250. Cited by Stachel as the earlier recognition of the tetrahedral Jitterbug motion.
