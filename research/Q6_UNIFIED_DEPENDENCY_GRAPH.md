# THEOREM — unified dependency graph and unresolved-problem register

**Date:** 3 December 2026
**Baseline:** `theorem` `origin/main` @ `f90cde93`; `rgs-qlg-quaternion-bridge` @ `7842c60`
**Companion documents:** `THEOREM_15_ISSUES_DEPENDENCY_AUDIT.md`, `PELLIS_UNIFIED_BIBLIOGRAPHY_AUDIT.md`, `Q6_CARTAN_UNIFIED_MATHEMATICAL_STATUS.md`, `collaborations/pellis/12_UNIFIED_TWO_REPOSITORY_AUDIT.md` (+§1.1 update)

**Edge-label discipline:** every edge is classified **PROVED / EXACT CERTIFICATE / NUMERICALLY VERIFIED / CONDITIONAL / CANDIDATE / HYPOTHESIS / OPEN**. A thematic relationship is never represented as a proven mathematical dependency. "Depends on" means *uses as input*; "implies (proved)" means *mathematical consequence under stated hypotheses*.

---

## 1. Node inventory

| ID | Node | Repo / locus | Epistemic state of node itself |
|---|---|---|---|
| N1 | Q6 cubical complex (64/192/240/160/60/12/1) | both repos | PROVED/EXACT counts |
| N2 | Cubical cochain complex, `d²=0`, Hodge Laplacians | both repos | PROVED identities + NUMERICALLY VERIFIED spectra |
| N3 | DEC/FEEC Whitney operators, partition of unity | both repos | PROVED formulas + NUMERICALLY VERIFIED |
| N4 | Scalar `L_Q6` spectral theorem | both repos | PROVED |
| N5 | Ideal-selected scalar intertwiner (64-dim) | theorem file 10 | PROVED (finite) |
| N6 | Rank-two deck-covariance criterion + SU(2) example | theorem file 11 | criterion PROVED; example NUMERICALLY VERIFIED; RGS-field satisfaction OPEN |
| N7 | Cartan/Palatini layer: coframe `E`, links `U∈SL(2,ℂ)`, holonomy, `F_f`, `T_f`, action `S_h`, analytic gradients | theorem `audits/rgs_q6_*` | NUMERICALLY VERIFIED |
| N8 | Cartan-side objects: `E∧_hE`, `D_A`, `D_A*`, 3+1 & 2+2 pairings | theorem `audits/rgs_q6_cubical_cartan_*` (PRs #691/#693/#695) | NUMERICALLY VERIFIED constructions |
| N9 | Quaternionic `SU(2)↔SO(3)` bridge, quaternions, `2I` | both repos (T063 PROVED; rgs implementations NUMERICALLY VERIFIED) | PROVED theorem + verified code |
| N10 | Anti-Twin / two-sheet / PSU constructions | both repos (three distinct meanings documented) | CANDIDATE/OPEN identifications |
| N11 | D6/Fibonacci six-orbit intertwiner | theorem T150; rgs `fibonacci_d6_channel_intertwiner.py` | PROVED on orbit; full-Q6 extension OBSTRUCTED |
| N12 | Vesica/Jitterbug/64-TG line (issues #398–#401, #409; PRs #388/#390/#394 merged) | theorem `research/`, `audits/jitterbug_*` | partial: static baselines verified; maps OPEN |
| N13 | PRISM product obstruction + chain-map variants | rgs `q6_prism_*` | embedding REFUTED; variants NUMERICALLY VERIFIED/OPEN |
| N14 | 2I / 600-cell / spherical space forms (S³/2I, Molien, Green) | theorem T021–T046, T157; rgs `binary_icosahedral.py` etc. | PROVED finite-group/spectral results |
| N15 | Pellis operator/function corpus (GSR, Unity, SSRN set) | `collaborations/pellis/`, `audits/pellis_constant_audits.py` | source audits done; operator definition OPEN |
| N16 | Morandotti/188D/Krist-All dossier | theorem `scripts/`, `reports/`; issue #109 | partially PROVENANCE VERIFIED; data gaps OPEN |
| N17 | DH phase operator + κ7 bigraded/Hodge/joint-intertwiner actions | theorem `audits/dh_q6_*` (PRs #696/#698) | EXACT CERTIFICATE (positivity, intertwiner); CANDIDATE as physics |
| N18 | Q6 monitoring suites (Hodge/Green–Kubo/Koopman/alarm) | theorem `scripts/q6_*`, `audits/q6_face_cochain_green_kubo.py` | NUMERICALLY VERIFIED; theorem audit = issue #636 OPEN |
| N19 | Continuum limit machinery (flat P1 Mosco; refinement modules) | rgs `flat_torus_*`, `mosco_torus.py`, `src/q6_dyadic_refinement.py`, `src/rgs_q6_cubical_refinement.py` | flat case PROVED under hypotheses; Q6/gauge/spinorial/Lorentzian OPEN |
| N20 | Issue/PR tracker layer (#632 meta; #84 port; #114 validation) | repo metadata | process layer |

## 2. Edges (typed)

### Algebraic/topological backbone

- N1 → N2 **PROVED**: cell counts and incidence matrices verified exactly (audit rows 8–10; `cubical_chain` PASS).
- N2 → N3 **PROVED**: Whitney/FEEC formulas are exact constructions on the cubical complex.
- N3 → N4 **PROVED**: `L_Q6=d*+δ` spectral theorem on the scalar complex (both repos).
- N4 → N5 **PROVED**: ideal intertwiner is an exact finite theorem on a declared 64-dim sector (file 10).
- N4 → N11 **PROVED (on orbit)**: D6/Fibonacci intertwiner exists on the six-state orbit; N4 → N11 **OBSTRUCTED** for the full space (orbit has 0 internal edges — joint-spectrum audit).
- N9 → N4 **PROVED**: `SU(2)↔SO(3)` is the standard double cover (T063); rgs implementation numerically verified.
- N9 → N6 **CONDITIONAL**: rank-two covariant Laplacian exists; deck covariance is a *condition* (C), proved algebraically, verified on a constructed example; satisfaction by actual RGS link fields **OPEN**.
- N14 → N4-adjacent spectra **PROVED**: S³/2I scalar/Dirac spectral data computed exactly (T021–T046; Ikeda/Bär literature comparators).

### Cartan layer (theorem-internal chain)

- N1 → N7 **NUMERICALLY VERIFIED**: links/coframes/holonomies defined on the certified complex.
- N7 → N8 **NUMERICALLY VERIFIED**: `E∧_hE`, `D_A`, `D_A*`, pairings are constructed and gauge-tested on the same complex.
- N7 → N7(EL) **NUMERICALLY VERIFIED**: analytic directional derivatives implemented; full-cell verification OPEN.
- N8 → N7(EL) **OPEN**: `K_e^{pair} =? K_e^{Palatini}` — the decisive unproved edge (see `Q6_CARTAN_UNIFIED_MATHEMATICAL_STATUS.md` §2).
- N7 → N19 **HYPOTHESIS**: no refinement/spectral theorem connects the linked complex to any continuum.
- N7 ↔ rgs prototypes **OPEN**: three discrete-gravity variable sets, no proved map (§7.3 of audit).

### Two-sheet / Anti-Twin / PSU

- N1 → N10 **NUMERICALLY VERIFIED**: antipodal `J=(1,…,1)` and sheet exchange `τ=σ_x` act on Q6 (proved permutation properties).
- N10 → N6 **CONDITIONAL**: two-sheet lift is exactly where deck covariance (C) bites; scalar version PROVED (file 10), rank-two criterion PROVED, explicit example NUMERICALLY VERIFIED.
- N10 → N17 **EXACT CERTIFICATE** (post-#698): `B=diag(σ^j M_{κ7}σ^{−j})` commutes with `T₀=P⊗σ`; `H_±=A+(B±½I)²+¾I ≥ 19/20 I` — exact finite positivity. **CANDIDATE** as a physical action; no field equation derived.
- N10 → N15 **OPEN**: any PSU/Anti-Twin ↔ Pellis-operator identification requires the undefined Pellis operator.
- rgs PSU/Anti-Twin BVP modules **NUMERICALLY VERIFIED** as computations; physical interpretation **CANDIDATE**.

### Vesica / Jitterbug / 64-TG (issues #398–#401, #409)

- N12 internal: static 64-TG baseline (#388) **NUMERICALLY VERIFIED**; one-panel coil/Kabsch/RL (#390) **NUMERICALLY VERIFIED**; Vesica–SoD–Jitterbug crosswalk (#394) **NUMERICALLY VERIFIED**.
- #398 map **OPEN** → #399 `A_a^m` **OPEN** → #400 torsion/`T·B_⊥` **OPEN** → #401 immersion **OPEN**; #409 coils **NUMERICALLY VERIFIED** baseline, extension OPEN.
- N12 → N7 **CANDIDATE**: both are "discrete geometry with independent connection-like variables" but share no proved object; the mixed-frame `A_a^m` (Ehresmann) and Q6 link `U_e` (lattice gauge) are different formalisms — do not identify.
- N12 → N9 **CANDIDATE**: icosahedral symmetry of Jitterbug endpoints vs `2I`/A₅ quotient — thematic, unproved.

### PRISM / 2I representations

- N13 **REFUTED**: `Q6 ↪ C₆₄□C₆³□C₅` impossible (proved obstruction theorem + test).
- N13 variants (chain maps, path homology, symmetry obstructions) **NUMERICALLY VERIFIED/OPEN** — weaker correspondences, not embeddings.
- N14 → N13 **CONDITIONAL**: `2I` acts on the 600-cell graph `Cay(2I,C_{10A})`; whether PRISM/Kathara/Kristall structures carry a compatible `2I`-action is OPEN (#669 WP1–3).
- #84 (Q6–D5 Wilson fibre) **NUMERICALLY VERIFIED in rgs**, port to theorem OPEN — exact quotient/kernel certificates exist; Bergman/Hua limit is a separate later theorem.

### Pellis / Morandotti correspondences

- N15 → N4/N5/N6 **OPEN**: Pellis-side operator not fully defined (domain, inner product, weights); the five-level ladder (collab/pellis/06) is the correct frame — current evidence reaches level 2–3 on the six-orbit only.
- N15 self-audit **EXACT CERTIFICATE**: `P_core(φ)=137.0359991647656…` algebraic identity (not α); GSR expectation convexity bound; Unity `N_cells` vs `N_A` relative diff 3.65e-05 — all conditional on declared inputs.
- N16 → N15-adjacent **CONDITIONAL**: Morandotti 188D triplet response `||R_geo A−AΠ_AT||_F=1.6473e-14` verified by replay; interpretation conditional on basis alignment; Krist-All enumerator claims UNVERIFIED (issue #109).
- N18 → N15 **OPEN**: monitoring suites are numerical diagnostics; no bridge to Pellis physics.

### Arithmetic layer (post-#696/#698)

- N17 → N4 **EXACT CERTIFICATE**: `A_dir=(1/5)I+(2/15)11ᵀ` commutes with direction shift `P`; DH order-4 class (90 four-cycles in `S₆`) acts on cubical cochains — exact finite construction.
- N17(q=7 κ7) → N17(q=5 DH) **PROVED rep equivalence / OBSTRUCTED operator ID**: `C₆`-module isomorphism exact (`XP=σX` normal basis); weighted-operator identification obstructed (joint intertwiner doc).
- N17 → N7/N8 **CANDIDATE**: whether `B` emerges from two-sheet coupling in the discrete action variation — the stated next question; **no derivation exists**.

## 3. Unresolved-problem register (consolidated)

| # | Problem | Blocking issue(s) | Cheapest decisive step |
|---|---|---|---|
| U1 | `K_e^{pair} =? K_e^{Palatini}` + covariant discrete Stokes | #690→Q9 | compare on representative 4-cell under both pairings |
| U2 | Full 60-cell gradient/gauge/Noether verification | #690 | vectorize existing representative-cell checks |
| U3 | 80-term log vs principal `log` uniform equivalence | #690 | high-precision `logm` comparison on random `H_f` |
| U4 | Signature convention `(+−−−)` vs `(−+++)` in Palatini contraction | #690 Q4 | author/Pellis confirmation or convention fix |
| U5 | D6/Fibonacci extension to full Q6 | #690 | needs different state space or induced construction |
| U6 | Deck covariance of actual RGS/PRISM link fields | #690 Q1 | run condition (C) on `rgs_q6_su2_connection`/`su2_wilson` fields |
| U7 | Three discrete-gravity prototypes unification | #690 Q5 | choose starting point with Pellis |
| U8 | Pellis operator definition | #690 Q6 | Pellis supplies domain/inner product/weights |
| U9 | κ7/DH action → field equation / coupling derivation | #698 follow-up | couple `B` to coboundary/Hodge variation |
| U10 | Vesica phase ↔ 8-panel map (#398) → `A_a^m` (#399) → torsion/`T·B_⊥` (#400) → immersion (#401) | #632 chain | start #398 |
| U11 | Eisenstein frame naturality (#671) → T158 (#669) → char-3 modules (#677) | #632 chain | start #671 |
| U12 | 188D/Krist-All provenance (#109) | #109 | commit artifacts or withdraw claims |
| U13 | Q6–D5 Wilson fibre port to theorem (#84) | #84 | mechanical port + exact checks |
| U14 | Jiles–Atherton validation (#114) | #114 | requires Zenodo data access |
| U15 | Four-suite mathematical audit (#636) | #636 | documentation + adversarial tests |
| U16 | Continuum limit (any variant) | all | no current path; research programme |
| U17 | `src/rgs_q6_*` drift (3 of 8 shared files differ) + two `12_*` dossier files + stale script names cited in issues #669/#671/#677 (`vesica_boundary_to_kappa7_glue.py`, `kappa7_field_certificate.py` → actual `vesica_eisenstein_c6_kappa7_bridge.py`) | housekeeping | single-source decision + issue-text correction |
| U18 | theorem full-suite pre-existing defects (10 collection errors) | housekeeping | fix pandas/syntax/import issues or document CI scope |

## 4. Executive summary — the three questions for Stergios Pellis

After consolidating both repositories, the 15 open issues, the bibliography and the post-#691 Cartan implementation, the mathematics has narrowed to a small number of decisive joints. The three questions that most deserve Pellis's direct attention:

**Q-A — The Cartan equation, not the Cartan objects.** All geometric ingredients now exist and are tested: independent coframe and SL(2,ℂ) links, holonomy curvature, torsion defect, the cubical `E∧_hE` 3-cochain `D_A(E∧_hE)`, its adjoint, and two candidate link covectors (`K_e^{Palatini}` from the analytic action gradient; `K_e^{pair}` from the 3+1/2+2 pairings). What is missing is *one computation*: does `K_e^{pair}` reproduce `K_e^{Palatini}` under a covariant discrete Stokes identity? If yes, the discrete Cartan equation is *derived*; if no, the correct pairing must be selected by a principle. **Question for Pellis:** which pairing/incidence convention does his own discrete-Cartan programme use, and does he have a preferred discrete integration-by-parts (Stokes) identity on cubical complexes?

**Q-B — Which two-sheet is the physical one?** The repository now contains *three* distinct two-sheet/Anti-Twin/PSU constructions plus the new κ7 bigraded action with an exact positivity certificate. They are not identified with each other and none is derived from a variational principle. **Question for Pellis:** in his operator framework, is the sheet exchange `τ=σ_x`, the fibre involution `ε=iσ₂`, or the Galois twist `B=diag(σ^jMσ^{−j})` the intended object — and what observable would distinguish them?

**Q-C — The Pellis-side operator.** Every bridge to Pellis's own functions (GSR, Unity Formulas, resonance problems) is blocked on the same point: the Golden Resonance Operator is not defined with domain, inner product, weights and state-selection rule in the source. Our audits show `P_core(φ)` is an exact algebraic identity and the GSR expectation is a convex combination bounded by the spectral maximum — neither derives α. **Question for Pellis:** can he supply the precise operator definition (Hilbert space, domain, normalized basis, weights), so that a level-3 intertwining statement can even be formulated?

*End of consolidation sprint 1. All statements above carry the epistemic labels of the cited sources; nothing here asserts a unified theory.*
