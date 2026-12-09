# THEOREM — audit of the 15 open issues: objectives, dependencies, status

**Date:** 3 December 2026
**Baseline:** `theorem` `origin/main` @ `f90cde93` (post-#707/#709); companion `rgs-qlg-quaternion-bridge` @ `7842c60`
**Scope:** all 15 open GitHub issues in `fabianleonaressi95/theorem`. This document records scientific objective, implementation/theorem dependencies, verified results, missing derivations, external data needs, acceptance criteria, inter-issue dependencies, recommended priority and parallelizability. **No issue status is changed by this document.**

Epistemic labels follow `collaborations/pellis/12_UNIFIED_TWO_REPOSITORY_AUDIT.md` §1. "Verified" below means: the underlying computation/test was executed and passed in the cited environment, not that a theorem is proved.

---

## Summary table

| Issue | Title (short) | Priority | Parallel? | Blocking dependencies |
|---|---|---|---|---|
| #690 | Joint two-repo audit for Pellis dossier | **DONE** (PRs #707, #709 merged) | n/a | none |
| #677 | T161 — 2I-stable enlargement of T159 glue in char 3 | Medium | Yes | #669, #671 |
| #671 | T159 — Vesica geometric frame + Eisenstein index-3 certificate | **High** (Vesica line root) | Partially | `vesica_boundary_to_kappa7_glue.py`, `kappa7_field_certificate.py` |
| #669 | T158 — Vesica–C6–2I compatibility + Molien–Green | High | Partially | #671; T157 spectral input; K7 field certificate |
| #636 | Mathematical audit of four Q6 monitoring suites | Medium | Yes | PRs #631/#633 (merged) |
| #632 | Tracker: recovered follow-ups (Jitterbug/Vesica/Cartan/…) | Meta | n/a | children #398–#401, #409, #629, #214 |
| #409 | Eight-panel Jitterbug coil coupling | Medium | Yes | merged #390; #398 for phase map |
| #402 | Unified theorem graph + bibliography + provenance | Medium | Partially | feeds on all; overlaps this sprint |
| #401 | Dynamic 64-TG/FCC-D3 → Jitterbug immersion | Medium | No (chain) | #398, #399, #400; merged #388/#390/#394 |
| #400 | Cartan torsion + T·B⊥ term | Medium | No (chain) | #399 |
| #399 | Mixed-frame law A_a^m | Medium | No (chain) | #398 |
| #398 | Vesica phase ↔ eight-panel Jitterbug map | **High** (Jitterbug line root) | Yes | merged #394; T098/T099 |
| #114 | Jiles–Atherton validation vs measured loops | Low/Medium | Yes | external Zenodo data |
| #109 | Morandotti provenance (188D NPZ, Krist-All enumerator) | Medium | Yes | external artifacts; PR #211 proposed |
| #84 | Port Q6–D5 Wilson integer fibre into theorem | Medium | Yes | rgs source modules |

Recommended execution order for the sequential chains: **#398 → #399 → #400** and **#398 → (#401, #409)**; **#671 → #669 → #677**. Everything else is parallelizable.

---

## #690 — Joint two-repository audit for the Pellis dossier

- **Objective:** joint deep audit of `theorem` + `rgs-qlg-quaternion-bridge` producing `collaborations/pellis/12_UNIFIED_TWO_REPOSITORY_AUDIT.md`.
- **Status:** **DELIVERED.** PR #707 merged (audit at theorem `5dda5d2a`, rgs `7842c60`); PR #709 merged the post-audit update to `f90cde93`. Full reproduction log, epistemic register and Pellis questions Q1–Q9 are in that document.
- **Verified results carried forward:** Q6 complex counts, scalar spectrum, ideal intertwiner (PROVED), deck-covariance criterion (PROVED algebraic), D6/Fibonacci six-orbit intertwiner (PROVED on orbit), PRISM non-embedding (REFUTED theorem), Cartan kinematics (NUMERICALLY VERIFIED), analytic link variation + Whitney 3-cochain + adjoints + pairings (NUMERICALLY VERIFIED, post-#691/#693/#695), κ7 bigraded action positivity certificate (PROVED finite).
- **Missing:** nothing further required by the issue itself; the open mathematical questions are tracked in §10 of the audit and in this sprint's other deliverables.
- **Dependencies:** none. **Priority:** closed-for-purpose (issue left open per instruction; recommend owner decide closure). **Parallel:** n/a.

## #677 — T161: 2I-stable enlargement of the T159 glue in characteristic 3

- **Objective:** determine whether the order-3 glue line `H=⟨[st]⟩≅C₃` can sit inside a larger `2I`-stable `𝔽₃`-module, with a marked `C₆≤2I` recovering the required local action — extending T158/T159 without contradicting the proved obstruction that `2I` cannot act on the single line.
- **Established dependencies:** T158 (#669) obstruction result; T159 (#671) frame/glue certificate — actual files `audits/vesica_eisenstein_c6_kappa7_bridge.py` + `docs/VESICA_EISENSTEIN_C6_KAPPA7_BRIDGE_2026-12-01.md` (issue-cited names `vesica_boundary_to_kappa7_glue.py`/`kappa7_field_certificate.py` do not exist — see #671); 600-cell `Cay(2I,C_{10A})` spectral decomposition (T157).
- **Verified results:** group-theoretic lower bound **proved in the issue text**: every nontrivial `𝔽₃[2I]`-module has dimension ≥ 4 (since `|GL_d(3)|` for d≤3 is not divisible by 5 and `2I≈SL₂(5)` is perfect with centre `C₂`). Existence in dimension 4 is **not** established.
- **Missing derivations:** construction/certification of smallest nontrivial `𝔽₃[2I]`-modules (modular composition factors, projective covers); restriction to `C₆` with Jordan-block analysis in characteristic 3 (`x⁶−1=(x²−1)³`); invariant discriminant pairing; lattice realization.
- **External data:** none beyond group-theoretic computation (GAP/Sage or exact linear algebra would help; currently numpy/sympy only).
- **Acceptance:** exact matrices/relations for `2I`; exact `𝔽₃`-module structure; certified invariant line or no-go proof; nondegenerate invariant pairing verified; T158 obstruction preserved.
- **Dependencies:** #669, #671. **Priority:** Medium. **Parallel:** Yes — pure finite-group/modular-representation computation, independent of the Jitterbug chain.

## #671 — T159: Vesica geometric frame selection and Eisenstein index-3 certificate

- **Objective:** derive, not assume, the Eisenstein frame identification `ρ(1)=e₁, ρ(ω)=−e₁−e₂` from Vesica geometry; certify that the three chord directions generate the index-3 ideal `(π)⊂ℤ[ω]`, `π=1+2ω`, `N(π)=3`; define and prove the division map `d_π:(π)→ℰ`.
- **Dependencies:** the issue text cites `audits/vesica_boundary_to_kappa7_glue.py` and `audits/kappa7_field_certificate.py`, but **neither filename exists in the repository** (checked @ `f90cde93`). The actual merged implementation is `audits/vesica_eisenstein_c6_kappa7_bridge.py` + `tests/test_vesica_eisenstein_c6_kappa7_bridge.py` + `docs/VESICA_EISENSTEIN_C6_KAPPA7_BRIDGE_2026-12-01.md` ("exact finite-algebra result, with an explicit open integral-lattice/continuum gate"). **Naming discrepancy to reconcile** — likely renamed during merge; the dependency is real but the cited paths are stale.
- **Verified results:** algebraic facts stated in the issue (`N(π)=3`, `[ℰ:(π)]=3`, `1+ω+ω²=0`) are elementary and checkable; the geometric selection is **OPEN**.
- **Missing derivations:** intrinsic geometric definition of the Vesica (circles, intersection points, orientation); proof that chord directions correspond to `π, πω, πω²` up to units; canonicality analysis of `d_π`; equivariance diagram.
- **External data:** none.
- **Acceptance:** exact-arithmetic script (preferably `audits/vesica_geometric_frame.py`), tests for relations/norm/index/invertibility/equivariance, textual certificate listing residual ambiguities.
- **Dependencies:** none blocking (inputs exist). **Priority:** **High** — it is the root of the Vesica→K7→2I chain feeding #669 and #677. **Parallel:** Partially — WP1–WP3 can proceed independently of #669; WP5 touches the chain complex used by #669 WP3.

## #669 — T158: Vesica–C6–2I compatibility and Molien–Green transform

- **Objective:** falsifiably test whether the integral Vesica–Eisenstein–`K₇` structure is compatible with the `2I` representation theory of the 600-cell; classify `C₆≤2I`, restrict irreducibles, compare with the Eisenstein `C₆`-action, test glue `h=[st]` compatibility, and seek a Molien–Green operator.
- **Dependencies:** #671 (geometric frame); T157 600-cell results (Cayley graph `Cay(2I,C_{10A})`, spectral decomposition, Green pseudoinverse — already audited, do not re-certify); `K₇=ℚ(s,t)`, `s²=3`, `t³+t²−2t−1=0` certificate.
- **Verified results:** T157 spectral data (PROVED finite); the **obstruction** that the order-3 glue line cannot carry a nontrivial `2I`-action while staying invariant is established (basis for #677).
- **Missing derivations:** classification of order-6 subgroups of `2I`; exact restriction tables `Res^{2I}_{C₆}ρ`; intrinsic (non-imposed) `C₆`-action on the Eisenstein structure; glue compatibility map with kernel/cokernel; Molien–Green transform with derived normalizations.
- **External data:** none (finite group computation).
- **Acceptance:** reproducible subgroup/generator tables; exact restriction multiplicities checked by characters and matrices; explicit compatibility theorem or obstruction; transform with proof+exact tests or documented negative result.
- **Dependencies:** #671 (WP3–4), T157 (input). **Priority:** High. **Parallel:** WP1/WP2 parallelizable now; WP3–5 sequential after #671.

## #636 — Mathematical audit of the four Q6 monitoring suites

- **Objective:** theorem-level dossier for the Q6 cellular-Hodge / Green–Kubo / Koopman-EDMD / monitoring-alarm components merged via PRs #631/#633 — derivations, hypotheses, limitations, literature matrix, test-to-proposition crosswalk, adversarial tests.
- **Dependencies:** merged code `scripts/q6_dynamical_monitor.py`, `scripts/q6_monitoring_validation.py`, `audits/q6_face_cochain_green_kubo.py`, tests `test_q6_dynamical_monitor.py`, `test_q6_monitoring_validation.py`, `test_q6_hgk_monitoring_suite.py`. Baseline: Actions run 46443329877 (23 tests) + user-reported 51 tests.
- **Verified results:** the suites exist and pass; exact rational rank available in `q6_face_cochain_green_kubo.py`.
- **Missing:** the audit document itself; adversarial tests (linear drift, time-misaligned channels, causal leakage, threshold calibration); honest CI-width interpretation.
- **External data:** literature audit (Perplexity-style DOI-first review is allocated externally — must be evidenced, not fabricated).
- **Acceptance:** every test ID mapped to a statement + what it does NOT prove; literature with stable DOIs; mismatches recorded OPEN/BUG.
- **Dependencies:** none blocking. **Priority:** Medium. **Parallel:** Yes — documentation/audit work independent of all math chains.

## #632 — Tracker: recovered follow-up actions

- **Objective:** meta-issue tracking concrete follow-ups recovered from prior conversations: Vesica↔Jitterbug map (#398), mixed-frame law (#399), Cartan torsion/T·B⊥ (#400), dynamic 64-TG immersion (#401), discrete Cartan/Anti-Twin follow-up to #585, Q6 logical sectors/Clifford bridge (#214/#628), Green–Kubo physical implementation (#629).
- **Status:** tracker; children are the real work items. Already-completed items are explicitly listed and must not be duplicated.
- **Dependencies:** children #398–#401, #409, plus referenced #585 (merged spec), #629 (protocol), #214, #628.
- **Acceptance rule:** each subsection closes only with paths, commands, test results and epistemic classification.
- **Priority:** n/a (meta). **Parallel:** n/a — governs parallelization of children.

## #409 — Eight-panel Jitterbug coil coupling

- **Objective:** extend the merged one-panel coil model (PR #390: Gray path, Kabsch panel pose, SO(3) increments, Faraday emf, series RL) to an eight-panel symmetry-aware coupled system with mutual inductance and energy balance.
- **Dependencies:** `audits/jitterbug_coil_coupling.py`, `audits/jitterbug_gray_kinematics.py`, `tests/test_jitterbug_coil_coupling.py` (merged); issues #398–#401 for the phase/frame map (scientific boundary: coil parameters are not fixed by kinematics).
- **Verified results:** one-panel baseline exists and is tested.
- **Missing:** eight-panel geometry fixtures; Neumann mutual-inductance with convergence study; coupled ODE `d/dt[L(q)i+λ_ext]+Ri=0`; energy balance; symmetry/wiring analysis.
- **External data:** none for the model itself; real validation would need apparatus measurements (explicitly out of scope for claims).
- **Acceptance:** reproduced baseline report; all eight frame fits; reciprocity `M_ij=M_ji` and PSD inductance matrix; energy-balance residual; JSON report with hashes/units.
- **Dependencies:** #390 merged (done); #398 only for phase-panel identification. **Priority:** Medium. **Parallel:** Yes — largely independent engineering computation.

## #402 — Unified theorem graph, bibliography and provenance

- **Objective:** systematically harvest prior conversation results into the unified directed graph; provenance per node; typed edges (derivation/coordinate expression/compatibility); bibliography registry with DOI/stable URL; warning register.
- **Dependencies:** `docs/Q6_CHAT_ACTION_REGISTER.md`; theorem records T068/T079/T091/T092/T098/T099 and the Vesica–gradient–barycentre lineage; Jitterbug/pentagonal bridge; 64-TG/FCC-D3; Q6 Clifford/quaternion/2I; Pellis/Morandotti dossiers.
- **Verified results:** none yet — this is the graph construction task itself. Seed bibliography provided in the issue (Baldi 2020 Zenodo; Barrallo et al. 2015; Gray 2002; Matsumoto–Segerman 2019; Verheyen 1989; Kobayashi–Nomizu 1963; Krššák et al. 2019).
- **Missing:** the registry, edges, citations, warning register, count reconciliation.
- **External data:** bibliography primary sources.
- **Acceptance:** graph reproducible from committed registry; every bibliography item cited ≥ once; every edge has relation+provenance+caveat.
- **Dependencies:** conceptually feeds on all other issues but can proceed incrementally. **Overlaps this sprint's deliverables 2/5** — recommend merging efforts rather than duplicating. **Priority:** Medium. **Parallel:** Partially.

## #401 — Dynamic 64-TG/FCC-D3 immersion into the Jitterbug mechanism

- **Objective:** extend the verified *static* 64-TG/FCC-D3 reconstruction (63 vertices, 240 edges, 64 tetrahedra, 14 octahedral cavities, 24 square pyramids — PR #388) to a genuine kinematic immersion `F: Q_64TG → Q_JB` into the standard eight-panel Jitterbug.
- **Dependencies:** merged #388 (static baseline), #390 (one-panel coil/Kabsch/RL submodel), #394 (Vesica–Star-of-David–Jitterbug crosswalk); issues #398 (phase map), #399 (A-field), #400 (torsion) for the coupled extensions; bibliography Gray 2002, Verheyen 1989, Matsumoto–Segerman 2019, Fuller Synergetics §§608–609.
- **Verified results:** static cellulation counts; standard Jitterbug kinematics (eight rigid panels, 12 vertices, 24 rods, VE↔octahedron with icosahedral intermediate).
- **Missing derivations:** configuration spaces and constraints; incidence map with proof of embedding/immersion/quotient/covering; Jacobian rank/nullity along the whole branch; finite continuation through VE/icosahedral/octahedral poses; dynamics (masses, Lagrange multipliers) only after kinematics.
- **External data:** none.
- **Warnings (from issue):** static FCC/D3 cellulation does not determine a unique mechanism; local nullspace ≠ finite motion; six planar Vesica sectors ≠ eight panels.
- **Acceptance:** explicit coordinate/incidence maps; exact constraints + reproducible Jacobian rank audit; finite-branch continuation residuals; tests at the three distinguished configurations; typed classification.
- **Dependencies:** #398–#400 for full scope; the pure kinematic immersion can start once #398 fixes panel incidence. **Priority:** Medium. **Parallel:** No — end of a sequential chain.

## #400 — Cartan torsion from the full coframe and the T·B⊥ term

- **Objective:** derive `dE^a`, `dE^i` retaining all derivatives of `e`, `φ`, `A`; separate anholonomy/Ehresmann curvature/spin-connection/torsion; define `B_⊥` as a typed field; only then test a dimensionally consistent invariant/action `T·B_⊥` with independent variations.
- **Dependencies:** #399 (the `A_a^m` law and the starting identity for `dθ^m` is given in the issue); conventions fixed in issue (`E^a=e^a_μ dx^μ`, `E^i=φ^i_m(dy^m−A_a^m e^a)`, Weitzenböck gauge `ω=0` ⇒ `T^A=dE^A`).
- **Verified results:** the component identity for `dE^i` is supplied in the issue as the audit baseline — to be *checked*, not assumed.
- **Missing:** full derivation, covariance/Bianchi checks, `B_⊥` definition, scalar density, EL equations, boundary terms, comparison with standard torsion-linear/quadratic actions.
- **External data:** none.
- **Acceptance:** component derivation + symbolic checks; dimensionally consistent action; independent variation; covariance tests; nontrivial solution or proof of vanishing; no physical-coupling claim before derivation.
- **Dependencies:** #399. **Priority:** Medium. **Parallel:** No.

## #399 — Complete law for the mixed frame component A_a^m

- **Objective:** derive the Ehresmann connection coefficient `A_a^m` from the phase-to-panel embedding and Jitterbug configuration — transformation law, horizontal/vertical distributions, structure functions, curvature `F^m_ab` separated from Cartan torsion, integrability conditions, and a variational/kinematic selection principle.
- **Dependencies:** #398 (phase↔panel map supplies the embedding); fixed frame conventions in the issue; starting identity for `F_ab^m` supplied.
- **Verified results:** the local Ehresmann transformation law `A'_a{}^r = e_a{}^μ ∂_μ f^r + A_a{}^m ∂_m f^r` is stated as the identity to verify.
- **Missing:** everything constitutive — the law *selecting* `A` is the open problem.
- **External data:** none.
- **Acceptance:** coordinate-invariant statement; exact transformation law and curvature; nontrivial nonzero-curvature example + flat control; gauge-covariance/frame-invertibility/reconstruction tests.
- **Dependencies:** #398. **Priority:** Medium. **Parallel:** No.

## #398 — Vesica phase ↔ eight-panel Jitterbug frame map

- **Objective:** complete the missing map from Vesica/hexagram phase data to the eight rigid triangular Jitterbug panels, including oriented panel frames and hinge transitions — the root of the Jitterbug chain.
- **Dependencies:** merged #394 (Vesica–Star-of-David–Jitterbug crosswalk); T098/T099 phase map with branch/domain conventions; standard Jitterbug kinematics (Gray 2002, Verheyen 1989, Matsumoto–Segerman 2019, Barrallo et al. 2015, Baldi 2020).
- **Verified results:** the phase map and the crosswalk exist; the panel map does not.
- **Missing:** eight-panel incidence/hinge graph; phase-domain variables; candidate incidence map with injectivity/surjectivity/covering classification; panel frames; compatibility with rigid-panel constraints at VE/icosahedral/octahedral configurations.
- **External data:** none (classical geometry).
- **Warnings:** no assumed 6↔8 bijection; `V(γ)=√(2/3)EL cos γ` and `tan γ=√3 tan θ` retained only after checking Gray's angle definitions.
- **Acceptance:** incidence and frame matrices; exact identities where possible; residuals for numerics; tests for hinge incidence, rigidity, orientation, phase continuity, endpoints; diagram of all eight framed panels; typed graph edges.
- **Dependencies:** none blocking. **Priority:** **High** — unblocks #399→#400→#401 and informs #409. **Parallel:** Yes.

## #114 — Jiles–Atherton validation against measured ferromagnetic loops

- **Objective:** validate the scalar quasi-static Jiles–Atherton implementation against *measured* magnetic material data, separate from actuator mechanics.
- **Dependencies:** external datasets — INRIM first-magnetization curves (Zenodo 10725890); EMPIR HEFMAG hysteresis loops (DOI 10.5281/zenodo.5910892 — **retrieval unverified**, do not conflate with 5910892 vs 5910893); magnetic powders/MRE (Zenodo 17053338).
- **Verified results:** none — dataset schemas/licences/units unverified.
- **Missing:** schema-aware loader; train/test split by loops or specimens; loop-area/coercivity/remanence/RMSE comparison; parameter identifiability; quasi-static vs dynamic loss distinction.
- **External data:** **required** — the Zenodo records above.
- **Acceptance:** reproducible scripts/tests/provenance; held-out validation; explicit limitations; no industrial qualification claim.
- **Boundary (from issue):** a successful fit validates only the constitutive model on stated data — it does not establish torsion propagation, aether effects, or FDT–Maxwell coupling; fitted parameters must not be used as `(g_{Tα}), (m_T), λ_{BF}` without a separately derived map.
- **Dependencies:** none internal. **Priority:** Low/Medium. **Parallel:** Yes.

## #109 — Morandotti provenance closure (188D, Krist-All)

- **Objective:** close provenance gaps before treating the Morandotti dossier as self-contained: commit binary source artifacts with hashes; one-command audit from clean checkout; regenerate the 188D report; reproduce or withdraw the Krist-All 11,725-class / `K³=K²+I` claims.
- **Dependencies:** recovered artifacts — `actual_original_X_report_matrices.npz` (SHA-256 `74b3654b…`), `188D_FINAL_BUNDLE.zip` (`a2660035…`), `PRISM_KristAll_recovered_sources.zip` (`fd2ddd0e…`); audit scripts in `scripts/`, reports in `reports/`; PR #211 proposed (original-input replay regenerated all 13 arrays exactly, max diff 0).
- **Verified results:** hash verification + exact array-equality replay of the 13 NPZ arrays (per issue checkpoint); `||R_geo A − A Π_AT||_F = 1.6473e-14` vs `||P_G A − A||_F = 6.53706`; Krist-All 59-entry archive passes 69,120-state/index/supergolden/shift-order checks.
- **Missing:** 188D binary artifacts committed to git (clean-checkout CI replay not closed); original 64×3 `X_Oh` coordinates from the generator (not fitted); Krist-All 11,725-class enumerator/table, equivalence relation, K/W0 definitions.
- **External data:** the original 188D generator and Krist-All enumerator — **required**.
- **Acceptance:** artifacts committed with hashes; one-command audit; 188D report regenerated; Krist-All claims reproduced or explicitly withdrawn; CI green without synthetic data.
- **Dependencies:** supports S011 (PR #210) triplet-response statement. **Priority:** Medium. **Parallel:** Yes.

## #84 — Port and certify the Q6–D5 Wilson integer-fibre computation in THEOREM

- **Objective:** reproduce inside `theorem` the Q6–D5 Wilson integer-fibre construction currently living in `rgs-qlg-quaternion-bridge`, without runtime imports.
- **Dependencies:** mathematical specs already transferred — `docs/Q6_D5_INTEGER_FIBER_QUOTIENT.md`, `docs/Q6_D5_SATURATED_KERNEL_AND_TAIL_BOUND.md`, `docs/Q6_D5_WILSON_FIVE_TORUS_MARGINAL.md`, theorem records T005–T009; rgs source modules `rgs_q6_d5_*`, `rgs_q6_euclidean_time_wilson.py`, `rgs_q6_u1_*`, `rgs_q6_equivariant_cochains.py` and tests.
- **Verified results (in rgs):** exact quotient, positive fibre-summed weight, Fourier/Haar identities exist as finite certificates.
- **Missing:** everything in-repo — exact `QQ` kernel `ker(D1ᵀD1−12I)` (dim 5), Smith-normal-form saturated kernel (rank 124, quotient rank 5), unimodular splitting, Bessel majorant tail bound, certified remainder for the fibre sum, Poisson/Gaussian cross-check.
- **External data:** none (port of existing code).
- **Acceptance:** all tests run in theorem without bridge imports; exact integer/rational checks (not float rank); certified saturated basis; valid tail certificate; no Wilson→Bergman/Hua/QCD inference.
- **Dependencies:** supports S011 (PR #210) discrete-measure study. **Priority:** Medium. **Parallel:** Yes — self-contained port.

---

## Cross-issue dependency graph (issue level)

```
#398 (Vesica↔panel) ──► #399 (A_a^m) ──► #400 (torsion/T·B⊥) ──► #401 (64TG immersion)
      │                    │
      │                    └──► informs #409 (coil coupling, weak dep)
      │
#671 (Eisenstein frame) ──► #669 (T158 Vesica–2I) ──► #677 (T161 char-3 modules)

Independent / parallel: #636, #409*, #114, #109, #84, #402(↔this sprint)
Meta tracker: #632 → children above
Delivered: #690 (PRs #707, #709)
```

*S011 (PR #210) consumes #84 and #109 outputs but is itself a PR, not an open issue in this set.
