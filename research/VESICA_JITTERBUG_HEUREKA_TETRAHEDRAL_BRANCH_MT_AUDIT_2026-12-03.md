# Stachel's tetrahedral HEUREKA branch M_T: source audit and curvature implications

**Date:** 3 December 2026  
**Status:** analytical M_T reconstruction and 20-body Jacobian audit implemented; CI green. A plane-multiplicity invariant proves M_O and M_T are disjoint as full panel configurations.  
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

## 4. Mechanical mobility and a stronger branch-separation result

The same 20-body / 24-revolute-joint constraint model used for M_O has now been assembled for M_T. At five interior samples
\[
\lambda\in\{0.1,\ 0.2,\ 1/3,\ 0.4,\ 0.49\},
\]
the \(120\times120\) Jacobian has
\[
\operatorname{rank}J=113,\qquad \dim\ker J=7.
\]
Six null directions are global \(SE(3)\) motions; the seventh is the M_T branch tangent. Its relative constraint residual is between \(1.08\times10^{-11}\) and \(4.03\times10^{-11}\), including after quotienting global rigid motions. The sampled smallest nonzero singular value decreases from about \(0.184\) at \(\lambda=0.1\) to \(0.00742\) at \(\lambda=0.49\), indicating worsening conditioning as the singular octahedral endpoint is approached.

This is **NUMERICALLY VERIFIED instantaneous mobility along the ideal M_T coordinate family**, not a physical validation or a proof of global finite mobility beyond the explicitly reconstructed branch.

### The two branches do not meet as full panel configurations

A stronger invariant removes the apparent need to compare their endpoint tangents. Stachel's two alternatives have different panel-plane multiplicities:

- On \(M_O\), the eight triangular panels occupy the eight distinct face planes of an octahedron. The multiplicity pattern is
  \[
  \{1,1,1,1,1,1,1,1\}.
  \]
- On \(M_T\), opposite panel-plane pairs coincide and define the four planes of a regular tetrahedron. The multiplicity pattern is
  \[
  \{2,2,2,2\}.
  \]

The number of distinct unoriented planes and their multiplicities are invariant under every rigid motion and every permutation of the panel labels. Therefore the two families cannot intersect as configurations of the **same eight rigid panels**, at any regular parameter value.

At the special endpoint, both constructions can have an octahedral convex hull, but the panel coverings differ: \(M_O\) has eight distinct octahedral face panels, whereas \(M_T\) has four distinct face planes, each covered twice. Equality of convex hulls is not equality of mechanism configurations. The endpoint tangent-comparison proposal is therefore not a valid route to a two-dimensional configuration surface.

The executable comparison in scripts/audit_vesica_jitterbug_branch_separation.py checks the plane multiplicity patterns at five samples on each branch. This is a geometric invariant, not a numerical coincidence.

### Curvature consequence

Each regular branch remains one-dimensional after quotienting global \(SE(3)\):
\[
\dim(M_O/SE(3))=\dim(M_T/SE(3))=1.
\]
Hence the pullback of any curvature two-form to either branch vanishes:
\[
\iota_{M_O}^{*}\Omega=0,\qquad
\iota_{M_T}^{*}\Omega=0.
\]
Their disjoint union does not supply a two-dimensional admissible family or a closed mechanical loop. A nonzero mechanical curvature test still requires a separately established two-dimensional configuration family (or a larger configuration base with two independent admissible directions) and a specified connection.

Stachel's p. 458, Case 3, notes a two-parametric motion of the *spherical graph* in a degenerate case, but explicitly says that no corresponding motion of the HEUREKA polyhedron had been found. That graph-level freedom is not a mechanical two-DOF result. It is the remaining literature lead, not a demonstrated solution.

## 5. Implementation and next research gate

**Completed in this branch:**
1. Closed-form M_T tetrahedral coordinates for all eight panels, twelve shared vertices, and 24 ideal hinge-axis lines.
2. Five-sample geometric identity checks and all three landmark vertex multiplicity checks.
3. Full \(120\times120\) M_T revolute-joint Jacobian at five interior parameters.
4. Rank/nullity audit, with rank 113, nullity 7, and branch-tangent residual below \(4.1\times10^{-11}\).
5. Rigid-motion-invariant plane-multiplicity comparison proving M_O/M_T branch separation.
6. Regression tests and CI integration.

The next research task is no longer to join M_O to M_T. That route is excluded by the panel-plane invariant. Instead:
1. Re-examine Stachel's degenerate spherical-graph Case 3 and determine which graph degrees of freedom survive the full rigid-panel and DAP constraints.
2. Search for any additional mechanically admissible branch not covered by the M_O/M_T plane-incidence alternatives, without assuming that graph mobility lifts to body mobility.
3. If a second admissible direction exists, assemble the full nonlinear constraint set and test second-order/finite integrability before defining a 2D configuration base.
4. Only then specify a mechanical connection and compute holonomy/curvature on a nontrivial admissible loop.

No nonzero mechanical curvature is claimed.

## 6. Epistemic ledger

| Claim | Status |
|---|---|
| M_T is a separate one-parameter HEUREKA motion | **LITERATURE-SUPPORTED** (Stachel, pp. 455–456) |
| Opposite panel planes pair into the four planes of a regular tetrahedron | **LITERATURE-SUPPORTED** |
| Alternating normal orientation is required for DAP compatibility | **LITERATURE-SUPPORTED** |
| The r=0, 1:2 and 1:1 landmark descriptions | **LITERATURE-SUPPORTED; VERTEX MULTIPLICITIES NUMERICALLY CHECKED** |
| Eight M_T panel coordinates and twelve DAP shared points for 0<lambda<1/2 | **ANALYTICALLY RECONSTRUCTED; NUMERICALLY VERIFIED** |
| Unit panel edges and Stachel's oriented DAP angle across five interior samples | **NUMERICALLY VERIFIED** |
| M_T has one internal degree of freedom on its regular branch | **NUMERICALLY VERIFIED** at five samples: rank 113, nullity 7, tangent residual below 4.1e-11 |
| M_O and M_T share an octahedral convex-hull landmark | **LITERATURE-SUPPORTED** |
| M_O and M_T intersect as full eight-panel configurations | **EXCLUDED** by distinct plane-multiplicity invariants |
| Their disjoint union supplies a smooth 2D admissible configuration surface | **EXCLUDED**; no common panel state |
| M_T supplies nonzero mechanical curvature | **NOT ESTABLISHED** |

## References

1. H. Stachel, “The HEUREKA-Polyhedron,” *Colloquia Mathematica Societatis János Bolyai* 63 (1991; publ. 1994), 447–459, especially pp. 455–458, Figs. 7–8. [PDF](https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf).
2. H. F. Verheyen, “The complete set of Jitterbug transformers and the analysis of their motion,” *Computers & Mathematics with Applications* 17 (1989), 203–250. Cited by Stachel as the earlier recognition of the tetrahedral Jitterbug motion.
