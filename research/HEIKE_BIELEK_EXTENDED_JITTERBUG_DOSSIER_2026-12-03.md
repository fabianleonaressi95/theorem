# Heike Bielek / Extended Jitterbug — internal research dossier

**Date:** 3 December 2026  
**Purpose:** prepare a technically honest first discussion with Dr Heike Bielek (and, if available, Colin) about the relationship between the repository's Q6/Vesica/Jitterbug work and the In2Infinity Extended Jitterbug programme.

## 1. Scope and terminology

This dossier distinguishes:
1. the **standard Jitterbug mechanism** used by the current Gray-based repository kinematics;
2. the **Extended Jitterbug** as described by the In2Infinity group and its book, which must be studied from their own definitions before asserting equivalence;
3. the repository's **Q6 / 64-TG / Vesica constructions**, which may provide combinatorial, geometric or kinematic correspondences but are not automatically embeddings of the mechanism.

No identity between the standard and extended mechanisms is assumed. In2Infinity's public description identifies the Extended Jitterbug as a five-solid sequence:
Octahedron -> Icosahedron -> Cuboctahedron -> Snub Cube -> Rhombic Cuboctahedron.
The Cuboctahedron is central; the Snub Cube and Rhombic Cuboctahedron extend the classical sequence. Their D-orbital articles associate the sequence with geometric radii/ratios and discuss dual polyhedra. The first meeting should establish the exact configuration spaces, constraints, state variables, allowed deformations, and what "continuous transformation" means mathematically in their construction.

Primary In2Infinity sources to read:
- [D-orbital Geometry, Part 1](https://in2infinity.com/d-orbital-geometry-part-1)
- [D-orbital Geometry, Part 2](https://in2infinity.com/d-orbital-geometry-part-2)
- [Geo-Quantum Mechanics](https://in2infinity.com/theory/geo-quantum-mechanics)
- [Brillouin Zones and the Geometry of Ferromagnetic and Electrically Conductive Waves](https://in2infinity.com/brillouin-zones-and-the-geometry-of-ferromagnetic-and-electrically-conductive-waves/)
- [The Geometric Universe (2023)](https://www.in2infinity.com/books/geometric-universe)
- [Books catalogue](https://in2infinity.com/books/)

Access note: In2Infinity describes *The Geometric Universe* as a printed book, with no digital edition, while its page offers a free preview containing sample pages and the complete table of contents. This dossier uses the public articles and book-page description; it does not claim to have read the full 248-page book. The preview or a copy is needed for a chapter-by-chapter audit.

## 2. What In2Infinity publicly describes

The public account says the standard cuboctahedron -> icosahedron -> octahedron Jitterbug is extended by the Snub Cube and Rhombic Cuboctahedron, producing a five-form sequence. Part 2 associates the forms with ratios: Octahedron (1:sqrt(2)), Icosahedron (golden ratio), Cuboctahedron (equal edge/radius), Snub Cube (Tribonacci constant), and Rhombic Cuboctahedron (silver-ratio expressions). Part 1 discusses a compound with duals, including Cuboctahedron/Rhombic Dodecahedron and Icosahedron/Dodecahedron pairs, and describes a Rhombic Cuboctahedral model of 4D hypercubic space.

More specifically, their public D-orbital article describes the Rhombic Cuboctahedron-to-Snub-Cube transition as a 22.5-degree rotation of square faces about the x, y and z axes. It states that the Snub Cube is chiral, with clockwise and anticlockwise variants, and that both forms have 24 vertices; it associates the transition with a change in the proposed out-sphere radius from 1.4 Å to 1.35 Å. The Geo-Quantum Mechanics page separately describes the five-form sequence and a truncation operation, plus nested cube/octahedron compounds with nominal 50 pm and 100 pm mid-sphere scales. These are claims made by In2Infinity, not results reproduced by this repository.

For mathematical comparison, we need exact coordinate definitions and face lattices for the Rhombic Cuboctahedron and Snub Cube, the full vertex correspondence during the 22.5-degree twist, whether the transformation preserves specified edge lengths or only selected radii, the chirality branch convention, and the parameterization connecting all five forms. For the atomic claims, we also need the radius convention and source dataset, uncertainties, and a predeclared comparison protocol; matching selected radii is not by itself a validation of the geometric mechanism.

Terminology warning: do not conflate In2Infinity's "Rhombic Cuboctahedron" with the repository's rhombic triacontahedron/PRISM zonotope. The names denote different constructions unless an explicit coordinate/face-lattice isomorphism is produced. Likewise, the dual rhombic dodecahedron is not the rhombic triacontahedron.

## 3. Verified repository baseline

### Standard Jitterbug kinematics and panels
- Gray-based standard Jitterbug path and its 12-joint / 24-strut reference mechanism are implemented in `audits/jitterbug_gray_kinematics.py`.
- PR #635 (merged) adds all eight ordered sign-triple triangular panel frames along the sampled path: `audits/jitterbug_panel_frames.py`, tests and research note.
- The panel labels are `epsilon in {+1,-1}^3`; the panel-contact graph is Q3 (8 panel labels, 12 contacts, degree 3). The frames are right-handed SO(3) frames reconstructed from ordered panel vertices.
- The sampled path parameter is pseudo-arclength, not physical time.
- New exact combinatorial bridge (PR #699, draft): the T142 six-state Vesica hexagon is isomorphic to an induced C6 in the Q3 panel-contact graph after deleting one antipodal panel pair. The map preserves antipodality. Four antipodal-pair deletions are equivalent; the chosen pair is not yet physically or phase-selected. The omitted pair still has six shared-vertex contacts to the selected panels. This is not a 3D frame or kinematic lift.

### Q6 relation
- PR #422 (merged) establishes the exact combinatorial quotient `Q6 = Q3 x Q3 -> Q3_panel`, with 8:1 fibres, and a chain-map identity on the graph 1-skeleton.
- This is a graph quotient/product projection, not a graph covering, not an edge bijection and not a geometric immersion of the full Q6 complex.
- The split into first and last three bits is a declared convention. A physical phase/symmetry principle selecting it has not yet been derived.
- Important non-composition result: T143's six-state image at Q6 labels (3, 5, 9, 4, 2, 14) projects under the PR #422 first-three-bit quotient to only two panel labels (000 and 001). Its RGS AntiTwin p(g)=g xor 7 flips the last-three-bit fibre and leaves the panel label fixed. The Q6 complement xor 63 instead flips both blocks and changes the panel label. Thus T143's RGS AntiTwin and the Q6 complement are distinct involutions; the new C6 panel map is not obtained by naively composing T143 with the quotient.
- Exact lift obstruction in draft PR #699: any edge-preserving section of the selected connected C6 into Q6=Q3_panel x Q3_fibre must have constant fibre bits, because each panel edge already changes one base bit. Such a section intertwines base-only antipodality (XOR 56), not full Q6 complement (XOR 63). This rules out only an edge-preserving quotient-section lift, not longer-path or multi-fibre lifts.

### 64-TG / FCC-D3 reference geometry
- The 12 distinguished cuboctahedral points are congruent, after scale normalization, to the 12 Jitterbug joints.
- The eight ordered sign-triple panel triples are defined on that point set.
- Critical correction: the 24 Jitterbug rods are **not** edges of the FCC 64-TG edge list: direct comparison gives 0/24 overlap (integer-coordinate squared lengths 8 versus 2). Therefore the point-set congruence is not a cellular incidence embedding.

### Electromagnetic submodel
- PR #390 (merged) introduced the one-panel Kabsch/Faraday/RL model.
- PR #411 (merged) added an eight-coil coupling implementation.
- PR #414 (merged) uses the actual Gray motion, panel frames, finite-surface flux, a primary loop, coupled receiver circuits and a receiver-side energy audit.
- This is a conditional model, not an experimentally validated generator. In the declared symmetric source placement, coupling was very weak; the receiver-side energy identity is not the full primary-plus-actuator machine balance.

### Mixed frame and torsion kernels
- PR #638 (merged) supplies finite-difference audit kernels for a non-holonomic Ehresmann curvature, fibre-coordinate transformation, full mixed coframe, exterior derivative and Cartan torsion with a supplied spin connection.
- It verifies local identities for supplied fields. It does not derive the mixed field A from Vesica phases or Jitterbug panel geometry, and it does not define a physical torsion action.

### New 3D frame-audit stage (draft PR #700)

A follow-on audit has been added on a branch stacked on PR #699. It uses the actual Gray-continuation panel frames, reconstructs each of the six shared point joints independently from its two incident panel frames, and measures relative SO(3) frame rotations along the sampled path. It also checks that the two omitted panels each retain three contacts with the selected cycle.

Important limitation: the standard Jitterbug panels share point joints, not common edges. The data therefore do not define a unique hinge axis or hinge transport. The ordered product of relative frame matrices around the cycle telescopes to the identity by construction; it is explicitly classified as a frame-gauge identity, not physical holonomy or zero Cartan curvature. GitHub Actions run 47136239068 completed successfully: the exact C6 audit and 3D frame audit passed, and all 6 regression tests passed. At ds=0.02 the maximum shared-joint reconstruction residual is 2.22e-16, relative-rotation orthogonality residual 1.29e-15, determinant error 8.88e-16, and cycle-product-minus-identity residual 2.96e-15. These establish numerical consistency of the implemented frame convention only; they do not supply a physical hinge connection, Cartan curvature or nontrivial holonomy.

### Candidate point-joint transport comparison (draft PR #703)

A further numerical stage tests two explicit shortest-arc SO(3) transport conventions on the six selected panel contacts:
- centroid-ray transport, mapping the joint-to-centroid ray of panel a to that of panel b;
- a label-dependent edge-ray comparator, mapping joint-to-lowest-index-other-vertex rays.

CI run 47138507150 passed the C6 audit, the existing 3D frame audit, candidate audits at ds=0.02/0.01/0.005, and 9 regression tests. The centroid-ray endpoint cycle angle converges to approximately 0.71225 rad; the edge-ray comparator converges to approximately 2.05539 rad. The sampled centroid-ray maximum approaches pi under refinement and is not claimed converged.

The disagreement between the two endpoint angles (approximately 1.34313 rad) demonstrates that point-joint incidence alone does not determine a unique transport. Both constructions are geometric conventions, not physical hinge laws. This comparison therefore strengthens the open-problem statement: a physical connection must be selected by additional kinematic, variational or constitutive data, not by panel incidence alone. See PR #703 and research/VESICA_JITTERBUG_JOINT_RAY_TRANSPORT_CANDIDATE_2026-12-03.md.
Important limitation: the standard Jitterbug panels share point joints, not common edges. The data therefore do not define a unique hinge axis or hinge transport. The ordered product of relative frame matrices around the cycle telescopes to the identity by construction; it is explicitly classified as a frame-gauge identity, not physical holonomy or zero Cartan curvature. The numerical audit and tests are committed but execution/CI validation is still pending.

## 4. Issue status and closure conditions

| Issue | Current status | Completed subtask | Still required |
|---|---|---|---|
| #398 Vesica phase -> eight panel frames | OPEN (reopened 3 Dec; graph seed in #699; 3D frame audit harness in stacked draft #700) | #635 canonical panel frames; #422 Q6/Q3 quotient; PR #699 exact C6-to-six-panel-subset graph isomorphism preserving antipodality | Select among four equivalent omitted antipodal pairs; reconcile the new panel map with T143's fibrewise xor-7 AntiTwin versus the xor-63 Q6 complement and the edge-section no-go; derive phase selection, SO(3) frame/shared-joint transport and compatibility along full Gray branch; no 6-to-8 bijection |
| #399 mixed frame A | OPEN | #638 local Ehresmann transformation/curvature audit | Derive/select A from the geometric phase-to-panel lift; non-fitted variational or kinematic principle |
| #400 Cartan torsion / T B_perp | OPEN | #638 full coframe and torsion computational kernels | Typed B_perp, invariant density, dimensions, independent variations and boundary terms; decide whether a nonzero coupling exists |
| #401 dynamic 64-TG -> Jitterbug lift | OPEN | #422 graph quotient; #635 target panel frames | Within-fibre coordinates y(a,b;t), higher-cell map, geometric immersion/obstruction, finite constrained continuation and collision/rigidity/closure checks |
| #409 eight-coil extension | OPEN for validation | #414 actual-motion coupled receiver model | Full source/actuator energy balance, winding/lead geometry, convergence, force/actuator dynamics and experiment |
| #402 unified graph/bibliography | OPEN | Existing crosswalk and provenance records | Reconcile theorem/issue provenance, bibliography and typed dependency edges without treating themes as proof dependencies |

## 5. Immediate scientific risks to avoid

- Do not identify the planar six-state Vesica sector with all eight spatial panels: the new exact graph bridge selects six panels after omitting an antipodal pair, and does not establish that the other two are physically redundant.
- Do not call the Q6 -> Q3 panel quotient a geometric immersion.
- Do not identify T143's RGS AntiTwin xor 7 with the Q6 bitwise complement xor 63; under the PR #422 quotient they act differently on the panel base and fibre.
- Do not claim an edge-preserving Q6 section of the C6 is equivariant under xor 63; constant fibre bits force base-only xor 56 antipodality.
- Do not call the 12-point congruence an FCC/Jitterbug cell-complex embedding.
- Do not treat a Jitterbug shared-vertex spherical joint as a rigid hinge: the current panel incidence records point contacts, and any additional hinge constraint would need separate evidence.
- Do not identify Ehresmann curvature with Cartan torsion.
- Do not claim a T B_perp action, generator output, energy gain or physical validation without the missing fields, action and full energy balance.
- Do not assume the Extended Jitterbug is merely a reparametrization of Gray's standard Jitterbug.

## 6. Questions for the first technical conversation

1. For the five-form sequence (Octahedron, Icosahedron, Cuboctahedron, Snub Cube, Rhombic Cuboctahedron), what are the exact vertex coordinates and face/edge incidence at each stage?
2. In the Rhombic-Cuboctahedron-to-Snub-Cube step, what exactly rotates by 22.5 degrees, how are the 24 vertices tracked, and how is the clockwise/anticlockwise chiral branch selected?
3. What is the transformation parameter and what constraints are maintained continuously between successive forms? Is it one linkage path, a sequence of distinct transformations, or a higher-dimensional family?
4. What are its primitive state variables, constraints, symmetry group and admissible deformations?
5. Which parts of the construction are exact and which are physical, numerical or interpretive?
6. Is there a canonical correspondence between its panels/vertices/rods and the standard eight-panel, 12-joint, 24-strut Jitterbug?
7. Does it have a natural phase variable or covering structure that could clarify the repository's open Vesica/hexagram-to-panel map (#398)?
8. How are the dual solids used, especially the Cuboctahedron/Rhombic Dodecahedron dual pair and the proposed 4D hypercubic-space construction? Is there a precise face-lattice or coordinate relation to our Q6/PRISM constructions?
9. What radius definition and empirical data are used for the proposed 1.35/1.4 Å and related correspondences, and what out-of-sample test would count as a successful prediction?
10. Are there known invariants, conserved quantities, stress/energy functionals or connection/frame fields in their formulation?
11. What would the authors regard as a meaningful, falsifiable mathematical comparison or joint result?

## 7. Proposed agenda and deliverable

The first meeting should be exploratory rather than a claim of unification:
- 10 min: Heike/Colin explain the Extended Jitterbug definitions and the book's central construction.
- 10 min: present the repository's verified standard-Jitterbug panel frames and exact Q6/Q3 quotient.
- 10 min: compare configuration spaces, incidence, phase variables and invariants; record mismatches as carefully as matches.
- 5 min: agree one narrow mathematical test, data exchange or follow-up note.

The immediate deliverable after the meeting should be a correspondence table with columns:
`In2Infinity object | repository object | proposed map | exact/numerical/candidate/open | test or obstruction`.

## 8. Epistemic labels

- **EXACT / PROVED:** finite combinatorial definitions and identities explicitly established in the repository.
- **NUMERICALLY VERIFIED:** sampled Gray-path frames, finite-difference geometry and tests with declared tolerances.
- **CONDITIONAL MODEL:** coil/circuit calculations under declared geometry, fields and circuit parameters.
- **CANDIDATE:** a possible phase/frame or geometric lift not yet derived.
- **OPEN:** the global Vesica phase map, the Q6/64-TG geometric lift, the constitutive A-field, the T B_perp action and full electromechanical validation.

This document is an internal preparation note, not a statement endorsed by In2Infinity and not a claim that the Extended Jitterbug has already been reconstructed.


## 9. New result: path-derived angular velocity and point-joint nullity (3 Dec 2026)

PR #703 now includes a separate kinematic audit, validated by GitHub Actions run [47139953566](https://github.com/fabianleonaressi95/theorem/actions/runs/47139953566). It differentiates the numerical Gray continuation, reconstructs each triangular panel's spatial angular velocity from all three vertex trajectories, and cross-checks it against the derivative of the panel frame.

At ds=0.02 (38 samples), residuals are:
- rigid-panel velocity fit: 3.9632e-4;
- frame derivative versus vertex-fit angular velocity: 1.44e-14;
- shared-joint velocity mismatch: 3.5423e-4.

For every one of the six selected C6 contacts and every sampled configuration, the point-joint angular-velocity compatibility matrix has rank 3 and nullity 3 when the two panel centroid velocities are fixed by the path. Thus the full three-vertex panel trajectories reconstruct a path tangent, but the point-joint constraint alone still leaves three angular-velocity degrees of freedom. The maximum relative angular-velocity norm is 2.83350 per unit pseudo-arclength parameter; it is not a physical angular speed.

This strengthens the dossier's distinction between exact incidence, numerically reconstructed kinematics, and a physically selected connection. No mechanical hinge law, physical-time parametrization, action principle or Cartan connection has yet been derived. See `research/VESICA_JITTERBUG_KINEMATIC_ANGULAR_VELOCITY_AUDIT_2026-12-03.md`.
