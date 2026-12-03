# Stachel HEUREKA Case 3: spherical graph mobility and mechanical-lift boundary

**Date:** 3 December 2026  
**Status:** source-derived combinatorial quotient; generic spherical-graph Jacobian numerically audited; rigid-panel lift remains open.  
**Primary source:** H. Stachel, “The HEUREKA-Polyhedron,” *Colloquia Mathematica Societatis János Bolyai* 63, *Intuitive Geometry* (1994), pp. 447–459, especially pp. 452–453 and 458–459, [author-hosted PDF](https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf).

## 1. Source statement

Stachel represents each triangular panel by an outward unit normal on the sphere. The eight endpoints are knots; the twelve DAP connections are equal-length spherical bars, with spherical length π−φ. The graph encloses six spherical quadrangles Q1,...,Q6.

In Case 3, at least two bars coincide. Stachel's explicit degeneracy is K145=K123. Completing the indicated quadrangle gives Q2=Q4, hence K236=K456, and Q6 collapses as well; moreover Q3=Q5. Stachel states that the spherical graph then admits a two-parametric motion, but that no corresponding motion of the HEUREKA polyhedron had been found. He conjectures that MO and MT may be the only motions realizable by the polyhedron.

## 2. Combinatorial quotient reconstructed

Use the six quadrangle labels with opposite pairs (Q1,Q6), (Q2,Q5), (Q3,Q4). The eight cube-graph knots are the triples choosing one label from each opposite pair: 123, 124, 153, 154, 623, 624, 653, 654. The twelve bars join triples differing in exactly one selected label.

Apply the two source identifications 154~123 and 654~623. The quotient therefore has six distinct knots. Removing duplicate bars yields seven distinct bars. Implementation: scripts/audit_vesica_jitterbug_case3_spherical_graph.py.

## 3. Generic infinitesimal mobility count

Each of six spherical knots has two local degrees of freedom, so the unconstrained tangent space has dimension 12. Seven fixed-bar constraints give a 7×12 Jacobian. Across 25 seeded generic configurations, computed rank is 7. Thus ker dimension is 12−7=5. Three kernel directions are global rotations. After quotienting SO(3), generic internal graph mobility is 5−3=2.

This is the generic local count for the quotient bar framework, not a finite-motion theorem. The tests use random nondegenerate spherical placements to verify generic Jacobian rank; they do not construct a particular finite Case-3 path satisfying the common bar length.

## 4. Why this is not yet a mechanical two-DOF result

The spherical graph retains face-normal directions and DAP bar lengths, but discards the translational placement of each triangular panel and the actual rigid-sector geometry. The two knot identifications are necessary graph degeneracies, not sufficient conditions for a realizable 3D panel assembly.

Consequently, the full mechanism Jacobian (20 rigid bodies, 24 revolute joints, 120 twist variables and 120 scalar instantaneous constraints) cannot honestly be evaluated at a Case-3 configuration until a compatible 3D pose is constructed. No arbitrary interpolation between MO and MT is introduced.

The mechanical lift must solve simultaneously for eight unit-edge triangular panel poses; twelve rigid DAP-sector poses and their two revolute axes; coincidence of the identified spherical knots and induced bar coincidences; fixed dihedral/sector-angle conditions; and full revolute-joint closure equations. Only after a solution exists should the 120×120 Jacobian be assembled and its nullspace quotiented by SE(3). A two-dimensional nullspace there would be a candidate instantaneous two-DOF mechanism; second-order integrability and finite continuation would still be required.

## 5. Result classification

- **Source-supported:** Case-3 knot identifications and Stachel's statement of two-parametric spherical-graph mobility.
- **NUMERICALLY VERIFIED (generic graph):** quotient has 6 knots, 7 distinct bars; generic spherical constraint Jacobian rank 7; 2 internal infinitesimal modes modulo rotations.
- **OPEN:** finite spherical motion at prescribed bar length for the exact degeneracy; compatible 3D panel/DAP lift; full mechanical Jacobian; second-order integrability; nonzero curvature.
- **Not claimed:** a two-dimensional HEUREKA mechanism, a Cartan connection, or physical curvature.

The negative result at the mechanical level is currently absence of a constructed lift, not proof that no lift exists. Stachel's conjecture that only MO and MT are realizable remains a conjecture, not a theorem established by this audit.
