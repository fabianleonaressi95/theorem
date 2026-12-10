# Q6–Adiprasito Theorem 9.2: canonical proof roadmap and dependency policy

**Status:** planning/control document; it proves no new mathematical statement.
**Canonical source crosswalk:** `research/Q6_ADIPRASITO_9_2_TWO_TARGETS_AND_GATE_MATRIX_2026-12-09.md`.
**Target correction:** `research/Q6_THEOREM_9_2_TARGET_AND_RAILWAY_DEGREE_AUDIT_2026-12-09.md`.
**Machine-readable graph:** `research/Q6_ADIPRASITO_9_2_DEPENDENCY_GRAPH.json`.

## 1. Purpose and non-negotiable rules

This document is the control plane for the Q6 application of Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Theorem 9.2. It prevents local computations, test-only PRs, and results for different manifolds from being silently assembled into a proof.

Every mathematical result has a stable node ID in the JSON graph. A node may be used as a dependency only at its recorded status and only for its recorded carrier, triangulation, coefficient field, and hypotheses.

Status vocabulary is fixed:

- `PROVED`: a mathematical proof with explicit hypotheses and scope is present.
- `EXACT_CERTIFICATE`: a finite exact computation/check certifies the stated finite claim; it is not automatically a proof of a universal theorem.
- `NUMERIC`: floating-point or numerical evidence only.
- `CONDITIONAL`: proved assuming listed hypotheses not yet discharged.
- `OPEN`: not established.

CI status is a separate axis: `PASS`, `FAIL`, `QUEUED`, `NOT_RUN`, or `UNKNOWN`. A CI pass does not upgrade a mathematical status. A queued or absent job cannot certify anything. A test-discovery check that reports zero tests is not a pass.

No transfer is allowed between Track A and Track B without an explicit theorem and a checked map. In particular, H0-only evidence for the 3-manifold cannot discharge the H0+H1 gate for the sphere.

## 2. The theorem and the two carriers

Theorem 9.2 concerns a triangulated rational `(d-1)`-manifold and its face-ring Artinian/socle quotient `B^*(M)). It asserts generic Lefschetz isomorphisms
`ell^(d-2k): B^k(M) -> B^(d-k)(M)`
for `k <= d/2`, together with the stated biased Poincaré non-degeneracy for squarefree monomial ideals. The railway/métro hypotheses are independent geometric obligations; they are not consequences of a Lefschetz determinant.

### Track A — first genuine non-spherical application

- `H`: genus-129 PL handlebody built from the Q6 graph.
- `M3 = D(H) ≅ #^129(S¹ × S²)`: closed PL 3-manifold; `d=4`.
- `K`: exact 3-subdivision of Q6, dimension 1; railway parameter `k=2`.
- Required ambient homology injections (5′)–(6′) run through degree `k-2=0`, hence H0 only.
- Lefschetz maps: `ell^4:B^0→B^4` and `ell^2:B^1→B^3`; `ell^0:B^2→B^2` is identity.

This is the recommended first theorem-level application because it is genuinely non-spherical and has the lower railway homology threshold. It is not complete: Conditions (1)–(3), the exact face-ring Artinian/socle algebra, biased pairings, and genericity remain open.

### Track B — stronger six-sphere/cubical 2-skeleton application

- `C=[0,1]^6`, `M6=D(C) ≅ S^6`, and `Delta=C^(2)`.
- `(f0,f1,f2)=(64,192,240)`; `dim Delta=2`, `d=7`, `k=3`.
- Conditions (5′)–(6′) run through degree `k-2=1`; because `H1(S^6;Q)=0`, every required neighbourhood and complementary piece must have vanishing H1.
- Lefschetz maps: `ell^7:B^0→B^7`, `ell^5:B^1→B^6`, `ell^3:B^2→B^5`, `ell:B^3→B^4`.

This track is retained as a separate stronger target. It is not the first implementation route and no Track A certificate can be reused as a Track B certificate.

## 3. Ordered proof programme

### Gate 0 — freeze mathematical input (before any downstream computation)

For each track, freeze and hash:
1. the exact ambient simplicial triangulation;
2. the exact embedded core as a subcomplex;
3. the coefficient field and chain conventions;
4. the vertex order and prefix convention;
5. the regular-neighbourhood and complement constructions.

A cubical CW model and a simplicial face-ring model are not interchangeable. The same triangulation must underlie the railway pieces and the face ring used later.

**Exit criterion:** canonical input manifest, deterministic reconstruction script, exact incidence checks, and regression tests for the embedded core, order and content hashes. The generator's JSON certificate must record the canonical tetrahedron-set hash and the complete core st-numbering. Until the corresponding workflow actually passes and uploads that certificate, downstream computations are exploratory only.

### Gate 1 — railway/métro geometry

For every required prefix in the one frozen order, construct the actual codimension-zero neighbourhood and complementary manifold piece. Prove:

1. Condition (1): regular-neighbourhood manifold and strong deformation retraction to the prescribed induced subcomplex, with the star-union identity in the common triangulation.
2. Condition (2): boundary trace is a regular neighbourhood in the boundary.
3. Condition (3): terminal link pieces and their complements have the required regular-neighbourhood/homotopy types, with hereditary compatibility.
4. Conditions (5′)–(6′): the actual inclusion/radial-projection maps induce injections into ambient rational homology through degree 0 for Track A, and through degree 1 for Track B.

Condition (4) is retained where required by the source's railway setup, but it must not be silently promoted to an extra manifold-métro condition in §9.3. Follow the source-checked distinction in the canonical crosswalk.

**Exit criterion:** prefix-by-prefix exact chain/homotopy certificates on the same pieces, independently checked. Connectedness, Euler characteristic, local link counts, or an audit of selected links alone do not prove an SDR or a métro.

### Gate 2 — global face-ring and Artinian/socle algebra

Using the exact triangulation frozen at Gate 0:
1. construct the Stanley–Reisner face ring over the declared field;
2. construct admissible linear systems of parameters / Artinian reductions;
3. identify and quotient the interior socle exactly as required in Theorem 9.2;
4. produce exact graded dimensions and multiplication matrices;
5. state the parameter space and admissibility conditions for the generic reductions.

Do not substitute the permutohedral toric Chow ring, the AHK ring, the Giesler Jacobian ring, or the torus hypersurface cohomology for this face-ring quotient. Any comparison requires a separately proved graded map with its kernel, image, grading, Lefschetz compatibility, and relevant squarefree ideals.

### Gate 3 — Lefschetz and biased Poincaré

For every required degree, compute the exact multiplication map and prove generic full rank. A determinant at one numerical point is not a genericity proof. An exact nonzero determinant at one admissible rational point can certify that the relevant determinant polynomial is not identically zero, provided the matrix really represents the required map and the point satisfies every admissibility condition.

Separately verify the biased Poincaré pairings on every squarefree monomial ideal in the theorem's stated range. Do not infer this clause from ordinary Hodge–Riemann relations on a different algebra.

### Gate 4 — theorem assembly

The final theorem PR must:
- cite each dependency node and exact source file;
- state the precise theorem and all hypotheses;
- assemble Gates 0–3 without changing carrier or triangulation;
- list excluded transfers and residual assumptions;
- receive independent mathematical review.

Only then may the Q6 Theorem 9.2 application be marked `PROVED`.

## 4. Existing work: use, but do not overread

| Existing artifact | What it supports | What it does not support |
|---|---|---|
| `theorems/T167-q6-square-complex-4d-handlebody-thickening.md`, `docs/Q6_PL_HANDLEBODY_DOUBLE_THEOREM.md` | Track A handlebody/double construction in stated model | Full railway Conditions (1)–(3), or algebraic Theorem 9.2 |
| `docs/Q6_CUBICAL_RAILWAY_NEIGHBOURHOODS.md` | H0 model for the stated cubical pieces | Exact star-based common-triangulation métro |
| `docs/Q6_THEOREM_9_2_BRIDGE.md` | Existing prefix/link diagnostics for stated Track A objects | Complete SDR, boundary and hereditary link proof |
| `research/Q6_CODIM_ZERO_METRO_FILTERED_NEIGHBOURHOODS_2026-12-09.md` | Track B candidate framework | Global métro realization and H1 gate |
| `research/Q6_METRO_CODIM2_AND_CAP_HOMOLOGY_2026-12-09.md`, `research/Q6_METRO_CODIM3_LINK_DISKS_2026-12-09.md` | Local link/cap diagnostics | Global Conditions (1)–(3) |
| `research/Q6_METRO_CODIM4_6_LINK_SCREEN_2026-12-09.md` | Higher-codimension incidence screen | PL recognition theorem |
| `theorems/Q6_AHK_GIESLER_AMBIENT_COHOMOLOGY_BRIDGE.md` and Giesler/Kodaira cards | Exact results for their toric/hypersurface/Jacobian objects | The Q6 manifold face-ring Artinian/socle algebra |
| `theorems/T204-lefschetz-existence-audit.md`, `T211-lefschetz-relative-full.md`, `T212-torus-lefschetz.md` | Their explicitly stated carriers and rings | The global `B^*(M3)` or `B^*(M6)` maps |

Selected 3D-link shelling is a local input only. A PL 3-manifold-with-boundary recognition result does not imply a 3-ball. The currently documented integration PR #1192 is not a dependency until its base, head, review, and checks are reconciled and merged; its successful local workflow does not close the global métro.

## 5. PR policy: no work without a theorem slot

Every PR in this programme must identify:
- one or more node IDs from `Q6_ADIPRASITO_9_2_DEPENDENCY_GRAPH.json`;
- the exact obligation it closes or the exact defect it fixes;
- its mathematical scope and non-claims;
- the source files, scripts, tests and reproducibility command;
- CI state separately from mathematical status;
- downstream nodes it unlocks.

PR categories: `FOUNDATION`, `LEMMA`, `CERTIFICATION`, `INTEGRATION`, `THEOREM_ASSEMBLY`, or `INFRASTRUCTURE_ONLY`. Infrastructure-only PRs never count as mathematical dependencies.

A PR is not a dependency merely because it is open, mergeable, or has a green unrelated workflow. A dependency becomes usable only after the referenced commit is merged (or explicitly pinned and independently reviewed for a temporary branch stack), its exact required checks pass, and the theorem card's scope matches the dependency node.

## 6. CI discipline

For every PR head SHA, record the required check names and exact run/job IDs. Distinguish:
- `QUEUED`: job exists but has not started; no test evidence.
- `IN_PROGRESS`: execution has started; no result yet.
- `PASS`: tests actually ran and passed; record counts.
- `FAIL`: tests ran and failed; preserve logs and classify failure.
- `NOT_RUN` / `UNKNOWN`: no usable evidence.

Before changing mathematical code, establish whether a failure is (a) test discovery, (b) environment/dependency, (c) generated-register drift, (d) assertion/data mismatch, (e) mathematical counterexample, or (f) scheduler/runner failure. Never weaken a mathematical assertion to fix infrastructure. Never report queued jobs as started or passed.

Avoid repeated dispatches on the same SHA. First inspect existing run/job states; dispatch only when there is no active or queued equivalent and the workflow is enabled. This document does not claim that any currently queued run has completed.

## 7. Immediate work queue

1. **Track A / Gate 0:** freeze the deterministic relative triangulation of `M3`, its embedded 448-vertex core, and the 448-vertex st-numbering in one hash-addressed manifest. The existing generator already constructs these objects; the remaining Gate 0 work is to validate and publish the reproducible manifest, then ensure the later star-union pieces use this exact triangulation and order.
2. **Track A / Gate 1 / Condition (1):** build explicit simplicial collapse or chain-homotopy/SDR certificates for every prefix. Do not use Euler characteristic as a substitute.
3. **Track A / Gate 1 / Conditions (2)–(3):** boundary and terminal-link hereditary certificates on the same triangulation.
4. **Track A / Gate 1 / (5′)–(6′):** pin the already documented H0 candidate-piece audit to the exact same geometric pieces and inclusion maps.
5. **Track A / Gates 2–3:** only after Gate 1 closes, build `B^*(M3)`, its two nontrivial Lefschetz maps, and all required biased pairings.
6. Keep Track B as a separate queue. Its first decisive filter is exact H1 of every candidate neighbourhood and complement; a single nonzero H1 rejects that candidate order.

## 8. Sources

- K. Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, arXiv:1812.10454, Theorem 9.2 and §§7.1, 9.2–9.4: https://arxiv.org/abs/1812.10454
- Repository source-checked crosswalk: `research/Q6_ADIPRASITO_9_2_TWO_TARGETS_AND_GATE_MATRIX_2026-12-09.md`.
- Track B dimension/gate correction: `research/Q6_THEOREM_9_2_TARGET_AND_RAILWAY_DEGREE_AUDIT_2026-12-09.md`.

**Current theorem status: OPEN on both tracks. This roadmap is a dependency/control artifact, not a proof.**
