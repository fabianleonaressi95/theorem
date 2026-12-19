# From Cardinality to Physical Necessity
## A falsification framework for the kernel-64 / Q6 correspondence

**Status:** RESEARCH PROGRAM — all source-to-target and physical claims remain OPEN unless explicitly marked otherwise.  
**Date:** 2026-12-10  
**Repository context:** `fabianleonaressi95/theorem`, following the source audit in PR #1229.  
**Purpose:** Define tests that could establish, constrain, or refute a correspondence between François Mathieu's kernel-64 aggregation and the six-dimensional binary cube (Q_6), without treating shared cardinality as evidence of structural or physical equivalence.

---

## 1. Executive statement

Mathieu's reply clarifies that *kernel-64* was introduced as a cybernetic/computational aggregation nucleus. In the described scaling construction, a Planck Spherical Unit of radius \\(\\ell/2\\) is compared with a characteristic aggregation scale (2\\ell). The linear ratio is four, hence the volumetric ratio is (4^3=64) and the surface ratio is (4^2=16).

This derivation does **not** specify six independent binary variables, an aggregate-level indexing scheme, an adjacency relation, an incidence structure, or a canonical cubical complex. In particular, it does not establish that the 64 aggregates are the vertices of the six-cube.

The target object used in the Q6 programme is the standard binary cube
\\[
Q_6^{(0)}=\\{0,1\\}^6,
\\qquad |Q_6^{(0)}|=2^6=64,
\\]
with Hamming-one adjacency. Its cubical cell counts are (64) vertices, (192) edges, (240) square faces and (160) three-dimensional cubes. These are **target-side combinatorial facts**, not source-side facts about Mathieu's kernel.

The research question is therefore not whether 64 can be arranged as (Q_6) (it can), but whether independently justified source data, mathematical constraints, or a physical/variational principle select this arrangement over competing 64-element structures.

## 2. Epistemic and claim-status policy

Every statement in this programme must be assigned one of the following statuses:

- **PROVED:** a mathematical statement established from stated hypotheses.
- **EXACT_CERTIFICATE:** a finite exact computation with reproducible input, algorithm and output.
- **NUMERIC:** a numerical result whose precision, conditioning and error controls are stated.
- **CONDITIONAL:** a result that follows only after explicit additional hypotheses are supplied.
- **OPEN:** a question for which the required proof, data or physical evidence is absent.

A theorem about the target (Q_6) must never be reported as a theorem about Mathieu's kernel-64 unless a source-to-target map has independently been established. A computational certificate for (Q_6) certifies the target construction only.

### 2.1 Four levels that must not be conflated

1. **Cardinality:** two sets each contain 64 elements.
2. **Combinatorial equivalence:** a bijection preserves a specified graph, poset, incidence structure or cell complex.
3. **Geometric correspondence:** the map preserves the relevant metric, embedding, orientation, geometric data or other declared geometric structure.
4. **Physical equivalence:** the correspondence preserves the physical state space, dynamics, observables and (where relevant) amplitudes and probabilities.

Implication from one level to the next requires additional hypotheses. Equality of cardinalities alone implies none of the later levels.

## 3. Source facts and unresolved input

The source-side information currently available from the manuscript and Mathieu's clarification is:

- kernel-64 denotes an aggregation nucleus in an information-processing/coarse-graining framework;
- the stated scale comparison has linear factor (4), volume factor (64), and surface factor (16);
- the published manuscript does not supply an aggregate-level index set with six binary labels;
- it does not supply a kernel-64 adjacency matrix or incidence table;
- it does not establish a map from individual aggregates to vertices of the oriented EPRL 2-complex.

The following source data are therefore **OPEN / not supplied**:

- an explicit list of the 64 aggregates and their identities;
- a rule assigning labels to aggregates;
- an aggregate adjacency relation, with operational meaning;
- higher incidence data (faces, 3-cells, orientations and attaching maps);
- metric or embedding data, if a geometric correspondence is claimed;
- the physical state and amplitude data needed for an EPRL correspondence.

No missing source data may be inferred from the number 64, from symbolic associations, or from the target Q6 certificate.

## 4. The conditional cubical lift

Let (A) be the set of 64 source aggregates, if and when it is explicitly defined. A *conditional vertex-level Q6 identification* requires a bijection
\\[
\\phi:A\\longrightarrow \\{0,1\\}^6.
\\]

A *conditional graph isomorphism* additionally requires a source adjacency relation (\\sim_A) satisfying
\\[
a\\sim_A b
\\quad\\Longleftrightarrow\\quad
d_H(\\phi(a),\\phi(b))=1,
\\]
where (d_H) is Hamming distance.

Only under these hypotheses does the source adjacency graph become the 1-skeleton of the standard six-cube. A lift to the cubical 2-skeleton requires independently specified source square incidences that correspond to the 2-faces of the cube. A lift to higher-dimensional cells requires the corresponding higher incidence and attaching data.

Under the full cubical-complex hypotheses, the induced cellular chain map must commute with boundary operators:
\\[
\\partial_k^{Q_6} \, C_k(\\phi)
=
C_{k-1}(\\phi) \, \\partial_k^A.
\\]
This is a conditional structural statement. It is not evidence that Mathieu's original aggregates already carry these labels or incidences.

The existing PR #1229 audit and its exact certificate concern the standard target Q6 combinatorics. They do not fill in the absent source data.

## 5. Falsification programme

The following are research obligations, not established theorems.

### F1 — Cardinality non-identifiability

**Question.** Does the source information determine any adjacency structure at all?

**Test.** Construct explicit, mutually non-isomorphic graphs on 64 vertices and compare their invariants. The new exact witness compares Q6 with the bipartite 6-regular circulant graph on Z/64 having neighbour differences ±1, ±3 and ±5. Both have 64 vertices, 192 edges, degree six at every vertex and are bipartite, but their numbers of unoriented simple 4-cycles are 240 and 640, respectively.

**Result:** **EXACT_CERTIFICATE** for this finite graph-theoretic non-identifiability witness. The four-cycle count is an isomorphism invariant, so the two graphs are non-isomorphic despite sharing those coarse data. The certificate does not identify either graph with Mathieu's physical aggregates.

**Reproducibility:** run `python3 scripts/audit_kernel64_cardinality_nonidentifiability.py` and `python3 -m pytest tests/test_kernel64_cardinality_nonidentifiability.py`.

**Status:** the logical F1 witness is **EXACT_CERTIFICATE**; the source-specific question of what adjacency, if any, belongs to Mathieu's aggregates remains **OPEN**.

### F2 — Source incidence reconstruction

**Question.** Does an independently obtained aggregate-level adjacency/incidence table exist, and is it isomorphic to the Q6 cubical structure?

**Exact candidate comparison (not source reconstruction).** A pre-declared 4×4×4 periodic nearest-neighbour lattice has 64 vertices and 192 edges. Pair the six Q6 bits into three 2-bit blocks and use the Gray cycle
\[
00\mapsto0,\quad 01\mapsto1,\quad 11\mapsto2,\quad 10\mapsto3.
\]
This gives an explicit bijection from \(\{0,1\}^6\) to \((\mathbb Z/4\mathbb Z)^3\) that maps Hamming-one edges exactly to periodic nearest-neighbour edges. Therefore the two **1-skeleta are graph-isomorphic**.

The higher cells do not agree under the natural 3-dimensional cubical cellulation of the periodic lattice:
- Q6 has \(\binom 62 2^4=240\) square 2-faces and \(\binom 63 2^3=160\) 3-cubes;
- the 4×4×4 periodic 3-torus cellulation has 192 square 2-cells and 64 3-cells.

Thus this explicit graph isomorphism does **not** establish an isomorphism of the natural cubical cell complexes. Boundary conditions also matter: the open 4×4×4 grid has 64 vertices but only 144 edges, with degrees 3, 4, 5 and 6. These calculations are exact finite certificates for the declared candidates only; they are not claims about Mathieu's aggregates.

**Reproducibility:** run `python3 scripts/audit_kernel64_3d_candidate_comparison.py` and `python3 -m pytest tests/test_kernel64_3d_candidate_comparison.py`.

**Source-data test still required.** Obtain source labels and incidence data without using Q6 as the construction rule. Check vertex degrees, edge count, connectedness, cycle structure, square incidences, higher-cell attaching maps and boundary identities. Compare canonical graph/cell-complex invariants before attempting an isomorphism.

**Pass condition.** A reproducible source dataset and an explicit isomorphism certificate, or a certified obstruction.

**Failure condition.** Missing, ambiguous or incompatible incidence data. A failure here refutes the proposed combinatorial identification in its stated form, not the mathematical validity of Q6 itself.

**Status:** candidate comparison **EXACT_CERTIFICATE**; source incidence reconstruction remains **OPEN**.

### F3 — Robustness against alternative 64-element geometries

**Question.** Is Q6 selected by source constraints, or merely one convenient arrangement?

**Test.** Pre-register a comparison class before examining outcomes. At minimum include:
- the 64-vertex six-cube graph;
- a 64-site three-dimensional aggregation candidate with explicitly declared boundary conditions and adjacency;
- other 64-vertex graphs or cell complexes satisfying the same source constraints, if any;
- randomized or degree-/incidence-matched null models where appropriate.

Compare candidates using only independently motivated criteria: source-derived adjacency, local incidence, symmetry, metric constraints, boundary structure, dynamical constraints and computational complexity. Do not select criteria after seeing which candidate favours Q6.

**Pass condition.** Q6 satisfies constraints that competing candidates fail, with the constraints justified independently of Q6.

**Status:** OPEN — comparison class and source constraints require specification.

### F4 — Variational or physical selection principle

**Question.** Does a physical or variational principle uniquely or robustly select Q6?

**Test.** State the configuration space, admissible alternatives, action/functional, constraints, boundary conditions and equivalence relation. Derive the candidate structure as a minimizer, stationary point, stable phase or uniquely admissible configuration. Establish whether the result persists under perturbations and changes of reasonable modelling assumptions.

**Pass condition.** A derivation that selects Q6 (or a sharply defined equivalence class containing it) without inserting the six-bit/cubical structure as an assumption.

**Failure condition.** Q6 appears only because it was chosen as the state-space carrier or because the functional was designed to favour it.

**Status:** OPEN.

### F5 — Discriminating observable and prediction

**Question.** Is there an observable whose predicted value or distribution differs between Q6 and competing 64-element models?

**Test.** Define the observable operationally; derive its predictions from each candidate model; specify parameter dependence, uncertainty, degeneracies and a feasible measurement or independent numerical test. The prediction must be made before fitting or selecting the result.

**Pass condition.** At least one robust discriminant with non-overlapping or statistically distinguishable predictions under stated assumptions.

**Failure condition.** All proposed observables depend only on cardinality or on assumptions shared by all candidates.

**Status:** OPEN — no discriminating observable established.

### F6 — EPRL amplitude-preserving correspondence

**Question.** Can a source aggregate structure be mapped to the oriented EPRL 2-complex while preserving the data that define the model?

**Test.** Specify the map on cells and verify compatibility with:
- face spins and admissibility conditions;
- edge intertwiners and their representation spaces;
- orientations and incidence conventions;
- boundary states and gluing;
- the relevant vertex/face amplitudes and the full amplitude under the declared map.

A bijection between 64 aggregates and 64 vertices, even if later established, is not sufficient. Nor may existing Q6 spinorial or connection data be silently identified with an EPRL state sum.

**Pass condition.** An explicit map and a proof of the required amplitude-preservation statement, with all conventions and domains stated.

**Status:** OPEN.

### F7 — Independent reproducibility and AI-contamination controls

**Question.** Could the apparent correspondence be an artefact of iterative pattern completion, shared assumptions or AI-assisted reasoning?

**Controls.**
1. Freeze and version the source manuscript, extracted equations and source data.
2. Separate source-side extraction from target-side Q6 construction.
3. Record every assumption and its provenance.
4. Have an independent researcher reconstruct source adjacency/incidence without access to the proposed Q6 labelling, where practicable.
5. Use at least two independently implemented exact checks for finite combinatorial claims.
6. Include negative controls and alternative candidate structures.
7. Pre-register discriminating criteria before comparing outcomes.
8. Treat AI-generated suggestions as conjectures until independently derived and checked; do not count repeated AI agreement as independent confirmation.
9. Publish failed tests, counterexamples and null results alongside positive certificates.

**Pass condition.** An independent reconstruction reproduces the relevant result from source data and declared rules, including the negative controls.

**Status:** OPEN.

## 6. EPRL correspondence: minimum mathematical specification

The EPRL question should be approached only after a source 2-complex or an independently justified source incidence structure is available.

Let (\\mathcal C_A) denote a source complex and (\\mathcal C_E) the oriented 2-complex used by the EPRL construction. A proposed map must state its domain and codomain on vertices, edges and faces, and specify whether it is an isomorphism, a subdivision map, a coarse-graining map or another structure-preserving morphism.

The required preservation statement must be written at the level of the actual amplitude, schematically
\\[
\\mathcal A_E(\\mathcal C_E; j_f,i_e,\\Psi_{\\partial})
=
\\mathcal A_A(\\mathcal C_A; \\text{mapped data}),
\\]
or as a precisely defined relation if equality is not the appropriate notion. This schematic equation is a research target, not a claim that such an amplitude on the source side has already been defined.

The manuscript's EPRL layer and the kernel-64 aggregation layer must remain separate until this structure is supplied.

## 7. Algebraic corrections in the manuscript

### Equation (14)

Mathieu confirms that the criticism is justified: under the definitions in the manuscript, the first two screening expressions give the mass factor (4\\ell/r_p), and the final expression should contain (2/\\Phi_p), not (2\\Phi_p).

**Repository treatment:** record this as an author-confirmed algebraic correction, while retaining the original equation and derivation in the audit trail. The correction does not validate the kernel-64/Q6 correspondence.

### Equation (15)

Mathieu reports that the PDF version currently in his possession displays the linear relation
\\[
r_p=4\\ell\\left(\\frac{m_\\ell}{m_p}\\right)
=\\frac{4\\hbar}{m_pc}
=4\\lambda_p,
\\]
with no square root.

The apparent square-root discrepancy must therefore be treated as a possible extraction artefact or manuscript-version discrepancy until the original rendered equations are compared. Do not claim a definitive correction to Eq. (15) from text extraction alone.

## 8. Symbolic recurrence and cognitive selection

The recurrence of 64-element constructions in unrelated contexts—including speculative geometries and historical symbolic systems—may motivate a study of pattern selection, but it is not evidence of a shared physical invariant.

The programme must distinguish:
- mathematical structures that follow from explicit axioms;
- structures chosen as convenient representations;
- historical or symbolic analogies;
- physical structures selected by dynamics or observation.

The same standard applies to the kernel-64 proposal and to Q6. Similarity, visual resemblance, numerology and retrospective pattern matching are not admissible substitutes for an invariant, a map or a prediction.

## 9. Decision rules

The project should report one of the following outcomes, without forcing a positive conclusion:

1. **Correspondence established at a specified level:** state exactly whether cardinal, graph, incidence, geometric or physical equivalence has been proved.
2. **Conditional correspondence only:** state all additional hypotheses and identify which are not supplied by the source.
3. **Alternative structure selected:** report the independently supported structure and why Q6 is not selected.
4. **No identifiable structure:** conclude that the source data underdetermine adjacency/incidence.
5. **Physical discrimination unavailable:** retain mathematical results but make no physical-equivalence claim.
6. **Correspondence falsified:** publish the counterexample or obstruction and narrow or withdraw the claim accordingly.

A negative result is a valid research outcome. The aim is not to preserve Q6 or kernel-64, but to determine what the available mathematics and physics actually require.

## 10. Immediate work plan

| Step | Deliverable | Acceptance criterion | Status |
|---|---|---|---|
| 1 | Freeze source manuscript and rendered Eqs. (14)–(15) | Version/hash and visual equation comparison | OPEN |
| 2 | Source-data specification for 64 aggregates | Explicit identities, labels and provenance | OPEN |
| 3 | Alternative 64-element candidate suite | Exact circulant null model; explicit periodic/open 4×4×4 candidates and graph-versus-cell distinction certified; broader source-constrained suite still required | PARTIAL |
| 4 | Independent adjacency/incidence reconstruction | Source-first method and certificate | OPEN |
| 5 | Variational selection analysis | Functional and admissible class stated | OPEN |
| 6 | Observable discrimination proposal | Derived predictions and uncertainty | OPEN |
| 7 | EPRL map specification | Cell map, representation data and amplitude test | OPEN |
| 8 | Independent replication | Separate implementation/researcher report | OPEN |

### Immediate boundary

Until Steps 2–4 provide source-side structure, the only justified statement is:

> The standard six-cube is a mathematically well-defined 64-vertex combinatorial structure, and a conditional cubical lift can be proved if the source aggregates are independently equipped with compatible binary labels and Hamming-one adjacency. The published kernel-64 construction, as presently documented, does not establish those hypotheses.

Until Steps 5–7 provide physical selection and discriminating predictions, no physical necessity or EPRL equivalence should be claimed.

---

## References and provenance

- François Mathieu, correspondence dated 2026-12-10, clarifying the intended cybernetic/computational meaning of kernel-64, the scale ratios, the absence of source adjacency/incidence data, the open EPRL correspondence, and the status of Eqs. (14)–(15).
- Repository audit: [PR #1229 — Audit Mathieu kernel-64 against Q6](https://github.com/fabianleonaressi95/theorem/pull/1229). The PR's conditional cubical lift and exact certificate apply to the target Q6 structure; they do not supply missing source-side aggregate data.
