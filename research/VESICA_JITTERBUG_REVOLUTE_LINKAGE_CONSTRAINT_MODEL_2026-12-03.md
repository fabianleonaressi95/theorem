# Jitterbug: literature-derived revolute-linkage constraint model

**Date:** 3 December 2026  
**Status:** architecture and generic mobility count audited; physical hinge-axis geometry remains open.

## 1. Why the point-joint model is not the physical Heureka mechanism

The current body-pin audit treats eight triangular panels as eight rigid bodies and the twelve shared panel vertices as twelve spherical/point joints. This is a useful idealized incidence model, but it is not the documented revolute-linkage architecture of the Heureka Octahedron.

Kiper's 2011 mechanical-engineering thesis describes the Heureka Octahedron as:
- 8 ternary links, corresponding to the triangular face links;
- 12 binary links, corresponding to the supporting-polyhedron edges / dihedral-angle-preserving (DAP) links;
- 24 revolute joints.

The three revolute axes on each ternary link are parallel and equidistant. The two revolute axes on each binary link intersect. The binary links preserve the dihedral angle along the edges of the supporting polyhedron. The assembly is specially overconstrained yet mobile with one degree of freedom. See Kiper, *Design Methods for Planar and Spatial Deployable Structures* (METU PhD thesis, 2011), pp. 6 and 54–56, especially §6.1.1:
https://open.metu.edu.tr/bitstream/handle/11511/21175/index.pdf

Related paper: G. Kiper and E. Söylemez, “Homothetic Jitterbug-like linkages,” *Mechanism and Machine Theory* 51 (2012), 145–158, DOI: https://doi.org/10.1016/j.mechmachtheory.2011.11.014.

## 2. Constraint graph

The natural combinatorial graph is the octahedral support:
- 8 triangular face-links (ternary bodies);
- 12 edge-links (binary DAP bodies);
- one revolute joint at each face-edge incidence;
- each triangular face has three incidences, giving 8 × 3 = 24 joints;
- each binary edge-link has two endpoint incidences, giving 12 × 2 = 24 joints.

This is a different mechanical graph from the current 8-body / 12-spherical-pin model. A binary link is not a point joint: it is a rigid body carrying two revolute axes.

## 3. Local revolute-joint constraints

For a revolute joint between rigid bodies A and B, the two axis lines must coincide in space. If the lines are represented by (p_A, u_A) and (p_B, u_B), with unit directions u_A,u_B, line coincidence requires parallel directions and zero perpendicular separation:
\[
u_A\times u_B=0,\qquad
(I-u_Au_A^T)(p_B-p_A)=0.
\]
At velocity level, the relative angular velocity has no component perpendicular to the hinge axis, and the relative velocity of a point on the axis vanishes. This gives five independent scalar constraints per generic revolute pair.

For the full assembly, the 24 joints therefore contribute 24 × 5 = 120 scalar joint constraints on 20 rigid links (120 twist coordinates before quotienting global Euclidean motion). The generic spatial Grübler–Kutzbach count is
\[
M_{\mathrm{generic}}=6(20-1)-5(24)=-6.
\]
The negative count does not mean “minus six physical motions”; it signals generic overconstraint. Mobility is possible only because special geometric dependencies among the axes make some nominal constraints dependent.

## 4. Special geometry that must be encoded

The literature reports these defining axis conditions:
1. On each ternary triangular link, its three revolute axes are parallel and equidistant.
2. On each binary DAP link, its two revolute axes intersect.
3. At each revolute joint, the axis carried by the ternary link coincides with the corresponding axis carried by the binary link.
4. The binary links preserve the dihedral angle of the supporting polyhedron.

These conditions are not interchangeable with spherical-joint coincidence at panel vertices. They define a different constraint Jacobian and a different mobility problem.

## 5. What can and cannot currently be computed

The repository contains panel geometry and point-joint incidence, but no CAD-derived or measured 3D hinge-axis coordinates, no link-local transforms for the 12 binary links, and no calibrated physical configuration path for the 24 revolute joints.

Accordingly, the new script audit_vesica_jitterbug_revolute_linkage_model.py audits only the literature-derived combinatorial architecture and generic mobility count. It explicitly reports the geometric axis audit as NOT_RUN. The regression tests verify the counts and prevent missing CAD geometry from being misrepresented as a successful physical-axis audit.

The next genuine numerical step requires a model file with, for every one of the 24 joints:
- the two incident rigid-link identifiers;
- a point on the hinge axis and a unit direction in a common world frame (or equivalent link-local axis data and link poses);
- the 8 ternary-link and 12 binary-link rigid transforms over the configuration path.

Then we can assemble the full nonlinear revolute-joint constraint map, differentiate it to obtain the velocity Jacobian, inspect its rank and singular spectrum along the path, and test whether the one-dimensional motion is selected by the special axis geometry. We should not invent these axis coordinates from the point-joint model.

## 6. Relation to the earlier point-joint result

The previous result remains valid for its declared model: eight rigid triangles plus twelve spherical/point joints have a 12-dimensional local configuration manifold, six dimensions of which are global SE(3), leaving six internal dimensions at regular configurations.

The literature-derived Heureka revolute-linkage is a different model. Its generic count is overconstrained and its reported one-DOF motion relies on special axis geometry. Therefore the six internal dimensions of the point-joint model neither contradict nor reproduce the one-DOF Heureka mechanism. A physical transport/connection should be derived only after the revolute axes and binary-link geometry are supplied and audited.

## 7. Epistemic status

- **LITERATURE-SUPPORTED:** 8 ternary links, 12 binary DAP links, 24 revolute joints; parallel/equidistant axes on ternary links; intersecting axes on binary links; special one-DOF overconstrained mobility.
- **EXACT COUNT:** generic Grübler–Kutzbach count is −6.
- **NOT YET NUMERICALLY VERIFIED:** the 24 actual hinge-axis lines, axis coincidence residuals, special-geometry dependencies, rank profile, and physical one-DOF path for the user's model.
- **NOT CLAIMED:** a physical Cartan connection, curvature, or equivalence between the current point-joint Gray branch and the Heureka revolute mechanism.
