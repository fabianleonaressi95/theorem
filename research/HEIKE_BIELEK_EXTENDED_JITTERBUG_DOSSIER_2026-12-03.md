# Heike Bielek / Extended Jitterbug — internal research dossier

**Date:** 3 December 2026  
**Purpose:** prepare a technically honest first discussion with Dr Heike Bielek (and, if available, Colin) about the relationship between the repository's Q6/Vesica/Jitterbug work and the In2Infinity Extended Jitterbug programme.

## 1. Scope and terminology

This dossier distinguishes:
1. the **standard Jitterbug mechanism** used by the current Gray-based repository kinematics;
2. the **Extended Jitterbug** as described by the In2Infinity group and its book, which must be studied from their own definitions before asserting equivalence;
3. the repository's **Q6 / 64-TG / Vesica constructions**, which may provide combinatorial, geometric or kinematic correspondences but are not automatically embeddings of the mechanism.

No identity between the standard and extended mechanisms is assumed. The first meeting should establish the exact configuration spaces, constraints, state variables, allowed deformations, and what the authors mean by "extended".

## 2. Verified repository baseline

### Standard Jitterbug kinematics and panels
- Gray-based standard Jitterbug path and its 12-joint / 24-strut reference mechanism are implemented in `audits/jitterbug_gray_kinematics.py`.
- PR #635 (merged) adds all eight ordered sign-triple triangular panel frames along the sampled path: `audits/jitterbug_panel_frames.py`, tests and research note.
- The panel labels are `epsilon in {+1,-1}^3`; the panel-contact graph is Q3 (8 panel labels, 12 contacts, degree 3). The frames are right-handed SO(3) frames reconstructed from ordered panel vertices.
- The sampled path parameter is pseudo-arclength, not physical time.

### Q6 relation
- PR #422 (merged) establishes the exact combinatorial quotient `Q6 = Q3 x Q3 -> Q3_panel`, with 8:1 fibres, and a chain-map identity on the graph 1-skeleton.
- This is a graph quotient/product projection, not a graph covering, not an edge bijection and not a geometric immersion of the full Q6 complex.
- The split into first and last three bits is a declared convention. A physical phase/symmetry principle selecting it has not yet been derived.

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

## 3. Issue status and closure conditions

| Issue | Current status | Completed subtask | Still required |
|---|---|---|---|
| #398 Vesica phase -> eight panel frames | OPEN (reopened 3 Dec; closed state was premature) | #635 canonical panel frames; #422 Q6/Q3 combinatorial quotient | Actual phase-to-panel map, branches, multiplicities/covering classification, compatibility along full Gray branch; no assumed 6-to-8 bijection |
| #399 mixed frame A | OPEN | #638 local Ehresmann transformation/curvature audit | Derive/select A from the geometric phase-to-panel lift; non-fitted variational or kinematic principle |
| #400 Cartan torsion / T B_perp | OPEN | #638 full coframe and torsion computational kernels | Typed B_perp, invariant density, dimensions, independent variations and boundary terms; decide whether a nonzero coupling exists |
| #401 dynamic 64-TG -> Jitterbug lift | OPEN | #422 graph quotient; #635 target panel frames | Within-fibre coordinates y(a,b;t), higher-cell map, geometric immersion/obstruction, finite constrained continuation and collision/rigidity/closure checks |
| #409 eight-coil extension | OPEN for validation | #414 actual-motion coupled receiver model | Full source/actuator energy balance, winding/lead geometry, convergence, force/actuator dynamics and experiment |
| #402 unified graph/bibliography | OPEN | Existing crosswalk and provenance records | Reconcile theorem/issue provenance, bibliography and typed dependency edges without treating themes as proof dependencies |

## 4. Immediate scientific risks to avoid

- Do not identify the planar six-sector Vesica/hexagram data with the eight spatial panels.
- Do not call the Q6 -> Q3 panel quotient a geometric immersion.
- Do not call the 12-point congruence an FCC/Jitterbug cell-complex embedding.
- Do not identify a Jitterbug shared-vertex contact automatically with a full rigid hinge without checking the mechanism constraints.
- Do not identify Ehresmann curvature with Cartan torsion.
- Do not claim a T B_perp action, generator output, energy gain or physical validation without the missing fields, action and full energy balance.
- Do not assume the Extended Jitterbug is merely a reparametrization of Gray's standard Jitterbug.

## 5. Questions for the first technical conversation

1. What precise mathematical object is called the Extended Jitterbug in the In2Infinity book: a linkage, a family of polyhedral transformations, a higher-dimensional configuration space, or a more general geometric construction?
2. What are its primitive state variables, constraints, symmetry group and admissible deformations?
3. Which parts of the construction are exact and which are physical, numerical or interpretive?
4. Is there a canonical correspondence between its panels/vertices/rods and the standard eight-panel, 12-joint, 24-strut Jitterbug?
5. Does it have a natural phase variable or covering structure that could clarify the repository's open Vesica/hexagram-to-panel map (#398)?
6. Are there known invariants, conserved quantities, stress/energy functionals or connection/frame fields in their formulation?
7. What would the authors regard as a meaningful, falsifiable mathematical comparison or joint result?

## 6. Proposed agenda and deliverable

The first meeting should be exploratory rather than a claim of unification:
- 10 min: Heike/Colin explain the Extended Jitterbug definitions and the book's central construction.
- 10 min: present the repository's verified standard-Jitterbug panel frames and exact Q6/Q3 quotient.
- 10 min: compare configuration spaces, incidence, phase variables and invariants; record mismatches as carefully as matches.
- 5 min: agree one narrow mathematical test, data exchange or follow-up note.

The immediate deliverable after the meeting should be a correspondence table with columns:
`In2Infinity object | repository object | proposed map | exact/numerical/candidate/open | test or obstruction`.

## 7. Epistemic labels

- **EXACT / PROVED:** finite combinatorial definitions and identities explicitly established in the repository.
- **NUMERICALLY VERIFIED:** sampled Gray-path frames, finite-difference geometry and tests with declared tolerances.
- **CONDITIONAL MODEL:** coil/circuit calculations under declared geometry, fields and circuit parameters.
- **CANDIDATE:** a possible phase/frame or geometric lift not yet derived.
- **OPEN:** the global Vesica phase map, the Q6/64-TG geometric lift, the constitutive A-field, the T B_perp action and full electromechanical validation.

This document is an internal preparation note, not a statement endorsed by In2Infinity and not a claim that the Extended Jitterbug has already been reconstructed.
