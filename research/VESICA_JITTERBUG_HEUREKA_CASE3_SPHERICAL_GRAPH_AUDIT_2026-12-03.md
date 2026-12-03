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

## 6. Explicit graph-to-panel lift system (new audit gate)

The quotient graph has six normal directions, but the mechanical assembly still has eight labelled triangular panels and twelve physical DAP joints. The Case-3 identifications identify panel normals; they do not merge physical panels or DAP joints. The seven distinct quotient bars must not replace the twelve physical joints in a lift calculation.

Let V be the original cube-graph panel set (|V|=8) and E its physical DAP-edge set (|E|=12). Assign one shared joint point x_e in R^3 to each physical edge and a plane offset h_f to each panel. The normal n_f is read from the explicit two-parameter Case-3 spherical family, with the two identified pairs sharing their normal. The ideal static constraints are:

- Panel-plane incidence: n_f dot x_e = h_f for every incidence e containing f (24 linear equations).
- Rigid triangular panels: for each panel and each pair of its three incident DAP points, ||x_ei - x_ej||^2 = 1 (24 quadratic equations; unit side is the normalization used by the Stachel reconstruction).
- DAP axis geometry: the two axes at edge e=(f,g) pass through the same x_e, have directions n_f,n_g, and retain n_f dot n_g = 1/3 for all twelve physical edges.

The executable assembly is scripts/audit_vesica_jitterbug_case3_panel_lift.py. It expands the quotient back to eight panels and twelve joints, assembles the 24x44 plane-incidence matrix, checks its row rank, and enumerates all 24 quadratic side constraints. It deliberately does not solve the nonlinear metric system or infer a mechanical DOF count.

Status: constraint system assembled; existence of a solution, its local Jacobian/nullity, second-order integrability, and finite continuation remain open. This makes the next computation well-defined without turning the graph's two infinitesimal modes into an unsupported two-DOF mechanism claim.