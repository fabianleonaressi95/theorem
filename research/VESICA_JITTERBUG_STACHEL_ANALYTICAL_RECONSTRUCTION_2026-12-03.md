# Analytical reconstruction of the Stachel HEUREKA/Jitterbug hinge axes

**Date:** 3 December 2026  
**Status:** source-derived analytical construction implemented; numerical identity checks included in CI; physical CAD/metrology validation remains open.

## 1. Primary source and what it actually specifies

H. Stachel, “The HEUREKA-Polyhedron,” *Colloquia Mathematica Societatis János Bolyai* 63, *Intuitive Geometry* (Szeged, 1991; published 1994), pp. 447–459. [Author-hosted PDF](https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf).

Stachel defines eight equilateral triangles inscribed in the eight faces of a regular octahedron. On each octahedron edge, the triangles in the two neighboring faces share one vertex; the twelve shared vertices divide their octahedron edges in the same ratio (t:(1-t)). The unscaled triangle side is
\[
l(t)=\sqrt{3t^2-3t+1}.
\]
Scaling by (1/l(t)) makes every panel side one. Stachel gives the octahedral branch (M_O), including the cuboctahedron at (t=1/2) and icosahedral positions at (t=(3-\sqrt5)/2) and (t=(\sqrt5-1)/2).

Crucially, Stachel then specifies the HEUREKA joint: the normals to the two neighboring triangle planes, through their common vertex, are the two revolute axes of a rigid connecting sector. The sector angle is (\pi-\varphi), where (\varphi) is the constant dihedral angle between neighboring panels. This is the missing analytical hinge-axis construction; CAD is not needed to define ideal axis coordinates.

## 2. Implemented construction

New executable audit:

- `scripts/audit_vesica_jitterbug_stachel_reconstruction.py`
- `tests/test_vesica_jitterbug_stachel_reconstruction.py`

For each signed octahedral face \((s_x,s_y,s_z)\in\{\pm1\}^3\), the three vertices are the shared points on its three octahedron edges. The octahedron is represented with vertices \(\pm e_i/\sqrt2\), so its edge length is one.

A crucial orientation detail is that the octahedral face-adjacency graph is bipartite. Faces with \(s_xs_ys_z>0\) use cyclic order \(x\to y\to z\to x\); faces with negative sign product use the reversed order \(x\to z\to y\to x\). Directed edge fractions are complementary on the two classes, so neighboring faces produce exactly the same shared point. In canonical coordinate ordering \(i<j\), the shared point uses fraction \(t\) from endpoint \(i\) for pairs \((0,1)\) and \((1,2)\), and fraction \(1-t\) for pair \((0,2)\). This implements Stachel's common-vertex condition without an inconsistent all-faces-same-orientation shortcut.

The panel normal is computed from its ordered triangle vertices and oriented outward. At each of the 12 octahedron-edge points, the two incident panel normals define two hinge-axis lines through that point.

This produces:
- 8 ternary triangular face-links;
- 12 binary DAP sectors;
- 24 revolute axes (two per binary sector; three per ternary face-link).

## 3. Geometric checks

For five parameter values, including both golden-ratio icosahedral values and the cuboctahedral midpoint, the audit checks:
1. all eight triangle side lengths equal one;
2. the three axes carried by each triangular face-link are parallel;
3. those three parallel axes are pairwise unit-separated;
4. the two axes of each binary DAP sector intersect at the shared octahedron-edge vertex;
5. the included angle between binary-link axes is constant and equals (\arccos(1/3)\), corresponding to the supplementary sector angle to the panel dihedral angle.

These are analytical consequences of the ideal construction and are tested numerically with floating-point residuals. CI now runs the five-parameter audit and its regression tests.

## 4. What this does not establish

This is **not** a measured or CAD-imported physical assembly. It does not validate manufacturing tolerances, material compliance, bearing dimensions, link thickness, collisions, actuator placement, load paths, or a particular real-world device. It reconstructs the ideal HEUREKA geometry from Stachel's published construction.

It also concerns Stachel's octahedral branch (M_O), not the separate tetrahedral branch (M_T) discussed in the same paper. The existence of (M_T) means the octahedral parameterization must not be presented as the complete motion space of the HEUREKA polyhedron.

The new source-derived axis lines can now serve as input to a genuinely mechanical next stage: construct the 20-body/24-revolute-joint constraint map, differentiate it, and inspect its Jacobian rank and nullspace along (M_O). That computation is distinct from the earlier eight-panel/twelve-spherical-point-joint model and from the centroid-ray transport candidate. No physical Cartan connection or curvature is claimed until the mechanical connection is selected and audited.

## 5. Epistemic status

- **LITERATURE-SUPPORTED:** Stachel's ideal octahedral HEUREKA construction and normal-axis DAP joint definition.
- **ANALYTICALLY RECONSTRUCTED:** all 8 panel triangles and 24 ideal hinge-axis lines.
- **NUMERICALLY VERIFIED:** side-length, parallelism, spacing, intersection and included-angle identities at five (t)-values.
- **OPEN:** comparison against a physical/CAD Heureka specimen; full 20-link/24-revolute constraint Jacobian and its mobility; actuation/dynamics; selection of a physical connection.
- **NOT CLAIMED:** a unique one-DOF motion for every possible configuration, nor a physical Cartan curvature.

## References

1. H. Stachel, “The HEUREKA-Polyhedron,” *Colloquia Mathematica Societatis János Bolyai* 63 (1991; publ. 1994), pp. 447–459, especially pp. 448–450 and Fig. 3. [PDF](https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf).
2. G. Kiper, *Design Methods for Planar and Spatial Deployable Structures*, PhD thesis, Middle East Technical University (2011), §6.1.1 and pp. 54–56. [PDF](https://open.metu.edu.tr/bitstream/handle/11511/21175/index.pdf).
3. G. Kiper and E. Söylemez, “Homothetic Jitterbug-like linkages,” *Mechanism and Machine Theory* 51 (2012), 145–158. [DOI](https://doi.org/10.1016/j.mechmachtheory.2011.11.014).
