# 12 — Unified two-repository audit: `theorem` × `rgs-qlg-quaternion-bridge`

**Prepared for critical review before submission to Stergios Pellis — 3 December 2026**
**Status of this document:** audit dossier. It reports what is actually present in the two repositories, what was re-executed, and which bridges are proved, numerically verified, conditional, open or obstructed. It does not assert that a unified theory is true.

This document complements, and does not replace, the merged Pellis dossier (`01`–`11` in this directory) and the cross-repository programme index `docs/UNIFIED_TWO_REPOSITORY_THEOREM_PROGRAM.md`. Where those documents already contain a proof, this audit cites it rather than re-proving it.

---

## 1. Scope, conventions and epistemic labels

**Repositories audited**

| Repository | URL | Audited `main` HEAD | Access |
|---|---|---|---|
| Primary | `https://github.com/fabianleonaressi95/theorem` | `5dda5d2a15f5c307c96db72f719f782324b7e8bd` (2026-12-03, "Add RGS/Q6 two-sheeted coverings research dossier (#688)") | local clone + `git fetch`; `gh` authenticated as repo owner |
| Companion (mandatory) | `https://github.com/fabianleonaressi95/rgs-qlg-quaternion-bridge` | `7842c60ff2cf6ce5554fe6d6c528355545293489` (2026-12-01, "Implement golden flat and Berry U(1) holonomy tests (#247)") | local clone + `git fetch` |

Both repositories were fully accessible. No part of this audit is simulated or inferred from documentation alone; every technical claim below is tied to a path, a commit, a command output, or an explicit derivation.

**Epistemic labels used**

- **PROVED / EXACT** — a proof or exact finite identity exists in the cited source and was re-checked.
- **NUMERICALLY VERIFIED** — a reproducible finite computation supports the statement; it is not a continuum theorem.
- **CONDITIONAL** — valid only under explicitly stated extra hypotheses.
- **CANDIDATE / HYPOTHESIS** — a proposed bridge not yet established.
- **OPEN** — requires new definitions, proofs, data or convergence arguments.
- **REFUTED / OBSTRUCTED** — a negative result with the same evidentiary weight as positive ones.

**Non-goals.** This audit does not modify code, data or the theorem register; it does not merge the repositories; it does not promote numerical audits to theorems; it does not derive any physical interpretation (wormhole, gravity, PSU as a physical object, fine-structure constant) that is not already derived in the sources.

### 1.1 Post-audit update — `theorem` `main` advanced to `f90cde93`

This audit was written against `5dda5d2a`; the dossier PR (#707) has since been merged and `main` has advanced through several further merges. Sections 2–12 below describe the state **at `5dda5d2a`** and remain the primary record; this subsection records what changed afterwards so readers can reconcile the two.

New `main` HEAD: `f90cde93` ("Unified two-repository audit dossier … (#707)"). Merged PRs materially affecting this audit's subject matter:

| PR | Content | Effect on this audit |
|---|---|---|
| #691 | `audits/rgs_q6_cartan_analytic_variation.py` — exact forward-mode analytic variation of the link Palatini action (`U_e(t)=e^{tX}U_e` convention), gauge covariance + vertex Noether check on one representative 4-cell; `audits/rgs_q6_cubical_cartan_3cochain.py` + `audits/rgs_q6_cubical_cartan_adjoint.py` — cubical Whitney product `E∧_hE`, covariant 3-cochain `D_A(E∧_hE)`, weighted adjoint `D_A*:C³→C²`; docs `RGS_Q6_ANALYTIC_CARTAN_VARIATION_IMPLEMENTATION.md`, `RGS_Q6_CUBICAL_WHITNEY_CARTAN_3COCHAIN.md`, `RGS_Q6_CUBICAL_CARTAN_ADJOINT.md`, `RGS_Q6_LINK_EL_VS_FACE_TORSION_TYPE_AUDIT.md` | Resolves gaps §6.4(1)–(2) **partially**; redefines gap (3) — see §6.4 update below |
| #693 | `audits/rgs_q6_cubical_cartan_4d_pairing.py` — cubical 3+1 pairing `C³⊗C¹→C⁴` inducing a link covector `K_e^{pair}`; antisymmetry fix projecting `D_A*` onto `Λ²` | New candidate object; equality `K_e^{pair} =? K_e^{Palatini}` is **OPEN** |
| #695 | `audits/rgs_q6_cubical_cartan_2_2_pairing.py` — Alexander–Whitney-type 2+2 pairing `B=E∧_hE` with face curvature variations `δF` | Second pairing convention; relation to #693's 3+1 pairing not yet compared |
| #696 | `audits/dh_q6_central_phase_operator.py` — Davenport–Heilbronn order-4 phase lifted to Q6 cubical cochains via the 90-element `(4,1,1)` conjugacy class of `S₆` | New arithmetic-to-geometry candidate; selection of the class not derived from a variational principle |
| #698 | `audits/dh_q6_kappa7_bigraded_action.py` (+ `joint_intertwiner`, `q6_hodge_action`) — two-sheet bigraded action `H = I₂⊗(A+I+B²) + τ_x⊗B`, `B=diag(σ^j M_{κ7} σ^{-j})` on the induced `C₆` orbit; **exact** positivity certificate `H_± = A+(B±½I)²+¾I ≥ 19/20 I`; Q6 Hodge coupling with `D₁D₀=0` chain maps | Exact finite results (PROVED as finite certificates); **not** a derivation of α, of a coupling constant, or of a field equation |
| #692/#694 | `audits/pellis_constant_audits.py` — dependency-free checks of the GSR spectral bound and the Unity Formula `N_cells` vs Avogadro count | Confirms doc 04/14 conclusions: algebraic identities only, conditional on declared spectra |

**Re-run evidence on `f90cde93` (this machine, same environment as §2):**

- `PYTHONPATH=. python3 -m audits.rgs_q6_cartan_analytic_variation` — directional derivative `0.5206975892022416`; gauge-covariance residual `1.33e-15`. Module's own scope note: derivative of the **80-term Log polynomial**, not yet proved equal to the differential of the untruncated principal logarithm.
- `PYTHONPATH=. python3 -m audits.rgs_q6_cubical_cartan_3cochain` — 160 oriented 3-cells, 240 face wedge cochains; `max|D_A(E∧_hE)| = 0.04658` — a **nonzero torsion-side residual**, explicitly *not* the link Euler–Lagrange covector.
- `python3 -m pytest` on the ten new test files (`test_rgs_q6_cartan_analytic_variation`, `test_rgs_q6_cubical_cartan_{3cochain,adjoint,4d_pairing,2_2_pairing}`, `test_dh_q6_{kappa7_bigraded_action,kappa7_q6_hodge_action,kappa7_joint_intertwiner,central_phase_operator}`, `test_pellis_constant_audits`) — **54 passed** in 50.5 s.

**Status changes relative to the tables below** (details in §6.4, §9):

- Row 14 (analytic gradients): **partially resolved** — analytic link/coframe gradients now implemented and gauge-covariant on a representative 4-cell; exhaustive verification over all 60 cells still pending.
- Row 15 (Noether): **partially resolved** — vertex Noether identity verified on the representative cell only.
- Row 16 (link EL = torsion): **refined, still OPEN** — `RGS_Q6_LINK_EL_VS_FACE_TORSION_TYPE_AUDIT.md` proves the two current objects live in different degrees (edge covector `K_e[X]` vs face 2-cochain `T_f`); direct identification is *not defined*. The correct Cartan object `D_A(E∧_hE)∈C³` now exists; what remains is the pairing/adjoint computation showing whether `K_e^{pair}` reproduces `K_e^{Palatini}`.
- New row: κ7 bigraded two-sheet action — exact positivity **PROVED** as a finite certificate; physical/variational derivation **OPEN**.

**Bookkeeping note:** `collaborations/pellis/` now contains *two* files numbered `12` (`12_UNIFIED_TWO_REPOSITORY_AUDIT.md` and `12_CONSOLIDATED_BIBLIOGRAPHY_REVIEW.md`); numbering should be reconciled in a future docs pass.

---

## 2. Reproduction environment and execution log

**Environment (single machine, all runs below)**

- OS: Linux 6.8.0-149-generic; Python 3.10.12
- numpy 2.2.6, scipy 1.15.3, pytest 9.2.0, networkx 3.4.2, sympy 1.14.0
- Working copies: detached worktrees of `origin/main` for both repositories (`theorem-main` @ `5dda5d2a`, `rgs-main` @ `7842c60`).

**Commands executed and results**

| # | Command (cwd) | Result |
|---|---|---|
| 1 | `python3 audits/rgs_ideal_q6_ideal_intertwiner.py` (theorem) | PASS — all three intertwining identities true; quotient sector dimension 64 |
| 2 | `python3 audits/rgs_ideal_q6_rank2_connection.py` (theorem) | PASS — residuals ≤ 2.3e-16; deliberate broken edge gives covariance residual 0.125 |
| 3 | `python3 audits/rgs_ideal_q6_antipodal.py` (theorem) | PASS |
| 4 | `python3 audits/rgs_ideal_q6_joint_spectrum_obstruction.py` (theorem) | PASS — six-state orbit is **not** Q6-graph invariant; 0 internal edges |
| 5 | `python3 audits/rgs_q6_two_sheeted_exact_checks.py` (theorem) | 7 tests OK |
| 6 | `python3 audits/rgs_cartan_lorentz_two_sheet.py` (theorem) | 11 tests OK |
| 7 | `python3 audits/rgs_discrete_cartan_action.py` (theorem) | 10 tests OK (≈5.7 s) |
| 8 | `python3 audits/rgs_q6_link_cartan_feec.py` (theorem) | 15 tests OK (≈25 s) |
| 9 | `python3 audits/rgs_ideal_q6_cochain_sectors.py` (theorem) | PASS — sector Euler characteristics even=1, odd=0 |
| 10 | `python3 audits/rgs_ideal_q6_cubical_chain.py` (theorem) | PASS — cell counts (64,192,240,160,60,12,1); `J_k=(-1)^k` commutes with boundary in all degrees |
| 11 | `pytest` 10 focused files (theorem) | **19 passed** |
| 11b | `pytest` quaternionic-Dirac/Hodge/cut-project/affine files (theorem, 6 files) | **32 passed** in 37 s |
| 11c | `pytest` T149 FEEC + chain homology + QLG-Dirac files (theorem, 4 files) | **18 passed** in 3 s |
| 12 | `pytest tests/` full suite, `rgs-main` | **1019 passed, 6 subtests passed** in 1033 s — clean on `7842c60` |
| 13 | `pytest tests/` full suite, `theorem-main` | **66 % at audit cutoff** (heavy test still running); 21 F / 2 E markers observed so far; 10 collection errors excluded — see §2.1 |
| 14 | Targeted `pytest` subsets in `rgs-main` (Cartan/holonomy/Pellis/D6/Dirac/Q6-complex/Spin(4) — 12 files) | **87 passed** |
| 15 | Targeted `pytest` subsets in `rgs-main` (Hodge/Whitney/PRISM/Kathara/SU(2)/2I intertwiner — 17 files) | **84 passed** in 61 s |
| 16 | Ad-hoc edge/face set comparison between `rgs-main/src/q6_complex.py` and theorem audit convention | edge sets and face sets identical after bit-reversal relabelling (§4) |
| 17 | Signature check on `hermitian_vector`/`ETA` in `audits/rgs_q6_link_cartan_feec.py` | `det X = t²−x²−y²−z²` while `ETA=(−1,+1,+1,+1)` — see §7.4 |

### 2.1 Theorem full-suite status and pre-existing defects

A full `pytest tests/` run on `theorem` `main` @ `5dda5d2a` was started with the ten collection-error files excluded (see below). **At the audit cutoff the run had reached ≈66 % of the suite and was still executing a heavy test; the output already showed 21 `F` markers and 2 `E` markers whose files are only named in the final pytest summary, which did not complete within the audit window.** The definitive full-suite tally is therefore left as an open reproducibility item; every test file pertinent to this dossier (rows 1–11c) passes. The following collection errors are **pre-existing on `main`** and unrelated to this documentation PR:

- `tests/test_hysteresis_antipodal_symmetry.py`, `tests/test_ja_local_identifiability.py`, `tests/test_morandotti_independent_remeshing.py`, `tests/test_q6_prism_axial_current_correlator.py` — `ModuleNotFoundError: pandas` (pandas is not in `requirements.txt`; only numpy/scipy/pytest are).
- `tests/test_q6_reynolds_weighted_hodge.py` — `SyntaxError` in `audits/audit_q6_reynolds_weighted_hodge.py` line 268 (literal `\n` inside a dict literal).
- `tests/test_qc_chain_square_hodge.py` — `IndentationError` in `audits/qc_chain_square_hodge.py` line 43.
- `tests/test_t037_multiplicity.py`, `tests/test_t038_rumin_reduced_differential.py` — `ImportError: cannot import name 'elements_2i'` from `audits/t035_exact_binary_icosahedral_model.py`.
- `tests/test_t045_individual_rumin_zeta_poles.py`, `tests/test_t046_hadamard_finite_part_determinants.py` — `SyntaxError` in `src/t045_individual_rumin_zeta_poles.py` line 11 (docstring text parsed as code).

These defects mean that "the theorem test suite is green" is **not** a true statement about `main` today; CI presumably runs per-file workflows rather than the whole `tests/` directory. This is reported as a reproducibility finding, not fixed here (documentation-only PR).

### 2.2 What a passing test is not

Every PASS above is a finite computational check. Per the repositories' own evidence policies (`rgs-main/README.md`, `collaborations/pellis/README.md`), a finite audit is not a continuum theorem, a proof of convergence, or a physical derivation. This audit keeps that separation throughout.

---

## 3. Module maps and traceability

### 3.1 `theorem` @ `5dda5d2a` — relevant modules

| Path | Role | Last-touch commit |
|---|---|---|
| `models/q6_topological_synchronization.py` | Q6 complex (tuple-vertex convention), NL/NLT Kuramoto models, `build_q6_complex()` | `6cf2e430` (2026-11-10) |
| `audits/rgs_ideal_q6_ideal_intertwiner.py` + `tests/test_rgs_ideal_q6_ideal_intertwiner.py` | Exact ideal-selected scalar intertwiner (file 10 theorem) | `b769067e`, `24b319c6` |
| `audits/rgs_ideal_q6_rank2_connection.py` + test | Rank-two SU(2) deck covariance (file 11) | `24b319c6` (PR #689) |
| `audits/rgs_ideal_q6_{antipodal,cochain_sectors,cubical_chain,joint_spectrum_obstruction,psu_intertwiner}.py` | Two-sheet/antipodal/joint-spectrum audits | `c740f257`, `5dda5d2a`, `24b319c6` |
| `audits/rgs_q6_link_cartan_feec.py` | Q6 link/face kinematics, Palatini prototype action, FEEC gradients | `5dda5d2a` (PR #688) |
| `audits/rgs_discrete_cartan_action.py`, `audits/rgs_cartan_lorentz_two_sheet.py`, `audits/rgs_q6_two_sheeted_exact_checks.py` | Prototype action / Lorentz algebra / two-sheet checks | `5dda5d2a` |
| `audits/dodeca_icosa_q6_discrete_cartan_action.py` and related `dodeca_icosa_q6_*` | Dodecahedron–icosahedron–Q6 Cartan/coframe experiments | various |
| `src/rgs_q6_{u1_transfer_operator,u1_character_electric_flux,equivariant_cochains,euclidean_time_wilson,oh_action,d5_*}.py` | Ported Q6/RGS modules — **subset of the companion repo's `src/`, see drift note §7.5** | `4476655b` (2026-11-09) |
| `src/t03x–t04x_*.py` | Binary-icosahedral (2I) representation, Rumin, torsion, zeta audits | various |
| `theorems/` (311 records), `docs/UNIFIED_THEOREM_EDGES.json` | Theorem register and dependency graph | — |
| `collaborations/pellis/01–11` (this file is `12`) | Merged Pellis dossier (PR #689) | `24b319c6` |
| `docs/RGS_Q6_{LINK_CARTAN_FEEC_PROGRAM,EXACT_LINK_VARIATION_AND_CARTAN_EQUATIONS,TWO_SHEETED_COVERINGS_NCG_WORMHOLE_BRANCHING,U1_*}.md` | Cartan/FEEC specs and two-sheet taxonomy | `5dda5d2a` |

Scale: 2,099 tracked files; directories of note — `theorems/` (311), `audits/` (381 files), `tests/` (326 test modules), `docs/` (207), `src/` (72), `models/` (78), `scripts/` (381), `collaborations/` (13). ~120 CI workflows under `.github/workflows/` (per-audit, not a single suite).

### 3.2 `rgs-qlg-quaternion-bridge` @ `7842c60` — relevant modules

| Path | Role | Last-touch commit |
|---|---|---|
| `src/q6_complex.py` | Canonical Q6 complex (big-endian int labels), `B1`,`B2` int8 incidence | `d93e91d` (PR #56) |
| `src/q6/` | Q6 package (`__init__.py` only, docstring conventions) | — |
| `src/holonomies.py` | SU(2) lattice links, path transport, gauge covariance (column-vector convention) | `c570cab` |
| `src/rgs_q6_su2_connection.py` | Covariant coboundary `D_U` on Q6 1-skeleton + Dirac–Kähler block operator | — |
| `src/rgs_q6_su2_wilson.py`, `*_wilson_*` | Wilson-loop/holonomy observables on Q6 | various |
| `src/rgs_q6_equivariant_cochains.py`, `rgs_icosahedral_q6_intertwiner.py`, `rgs_q6_oh_action.py` | Q6 cochain complex, A5/2I actions, O_h symmetry | various |
| `src/discrete_cartan_geometry.py` | Metric-compatible discrete connection, face holonomy + torsion closure defect | `d93e91d` |
| `src/discrete_spin_geometry.py` | Spin(4)/Clifford frame alignment on Q6 (explicitly *not* Levi-Civita) | `3ffcb3b` |
| `src/discrete_differential.py`, `discrete_dirac.py`, `dirac_kahler.py`, `overlap_dirac.py` | Discrete differential/Dirac operators | various |
| `src/unified_discrete_action.py`, `unified_discrete_gradients.py` | Coupled coframe/SU(2)/PSU-sheet Euclidean action **with analytic directional gradients** | `0a0c12d`, `82ba5b4` |
| `src/q6_hodge_laplacian.py`, `q6_geometric_hodge.py`, `q6_whitney_hodge.py` | Combinatorial/geometric/Whitney Hodge operators | `90d77f8`, `1ab5761`, `c2a9436` |
| `src/q6_barycentric_fem.py`, `barycentric_*.py` | P1 FEM / barycentric gradients | various |
| `src/q6_prism_*.py`, `q6_prism_map.py` | PRISM product graph, chain maps, obstruction theorems | `37ad631` (PR #208) |
| `src/kathara_*.py` | Kathara 15-line / cellular / chain-map modules | various |
| `src/quaternions.py`, `quaternion_bridge/`, `quaternionic_branch_junction.py`, `su2_lifts.py`, `binary_icosahedral.py`, `representations_2i.py`, `rotations.py` | **Quaternion bridge core**: Hamilton quaternions (scalar-first), SU(2)/SO(3) lifts, 2I elements, three-branch junction | `e95c9ea`, `ab1e41c`, `e56f2bb` |
| `src/clifford_qlg.py` | Lorentzian Clifford algebra, 2I-equivariant spinor kernels (η=diag(−1,+1,+1,+1)) | — |
| `src/lorentzian_biquaternion_lift.py` | SL(2,ℂ)/biquaternion lift on quaternion bridge | `ab1e41c` |
| `src/mobius_*.py`, `pin_mobius_lift.py` | Möbius orientation cocycle, Pin+(4) lift | `d93e91d`, `51fda8b` |
| `src/pellis_{d6_commutant,d6_operator_gate,su2_fibre}.py`, `fibonacci_d6_channel_intertwiner.py`, `psu_two_sheet_dirac.py`, `rgs_psu_*.py` | Pellis-facing finite operators and PSU two-field models | `3528fdc`, `ca0ff9d`, `4eb160d`, `6e7a48b` |
| `src/rgs_ellis_refinement.py`, `flat_torus_*.py`, `mosco_torus.py`, `wilson_refinement.py`, `q6_dyadic_refinement.py`, `rgs_q6_cubical_refinement.py`, `trigram_refinement_obstructions.py` | Refinement/Mosco programme (flat torus proved; curved open) | various |
| `src/vierbein/` (`construction.py`, `killing.py`, `audit.py`) | Vierbein from RGS covariance matrices; Killing audit | `52c21d9` |
| `src/rgs_psu_antitwin_qball_bvp.py`, `rgs_psu_qball*_bvp.py` | Nonlinear two-field Q-ball BVP models (separate from finite operators) | various |
| `src/su3/`, `su3_flavour.py`, `qutrit_*.py` | SU(3) flavour / qutrit networks | various |
| `docs/PELLIS_{A,B,C,D}_*.md`, `Q6_COMPLEX_FORMALIZATION.md`, `DISCRETE_CARTAN_Q6_PSU_ANTITWIN_IMPLEMENTATION_2026-11-27.md`, `UNIFIED_THEOREM_EDGES.json`, `RGS_PSU_FILE_INVENTORY.json`, `PROVENANCE_STATUS.json` | Pellis dossiers A–D, formalizations, provenance | `3528fdc`, `ca0ff9d`, `d566eda`, `ab1e41c` |

Scale: 1,395 tracked files; `src/` ≈100 modules, `tests/` 176 files, `docs/` 230, `experiments/` 324, `data/` 199. Four CI workflows (`tests.yml`, `python-package.yml`, `experiment-dependency-audit.yml`, `wilson-periodic-audit.yml`).

**Provenance caveat (rgs).** `PROVENANCE_STATUS.json` documents that several RGS data arrays were reconstructed from local files outside the repository (`/home/fabianleo/Scaricati/...`); `src/rgs_ellis_refinement.py::load_rgs_seed_data()` now rebuilds the 64-point O_h seed in-repo and verifies SHA-256 constants, but modules that consume `data/rgs_188d/*` or `data/q6/*.npy` inherit whatever provenance those files carry. Any claim resting on the *embedding* (as opposed to the abstract Q6 complex) is CONDITIONAL on that provenance.

---

## 4. The common object: Q6 and its three labellings

All three constructions describe the same abstract cubical complex — the 2-skeleton (and, where used, the full complex) of the 6-cube — but with **different vertex-label conventions**. This must be fixed before any matrix-level cross-repository comparison.

| Convention | Where | Rule |
|---|---|---|
| C1 — tuple vertices | `theorem/models/q6_topological_synchronization.py::build_q6_complex` | vertex = 6-tuple `(x0,…,x5)`; axis i flips position i |
| C2 — little-endian int labels | `theorem/audits/rgs_q6_link_cartan_feec.py::q6_edges`, `rgs_ideal_q6_*`, `audits/rgs_q6_two_sheeted_exact_checks.py`, and `rgs-main/src/rgs_ellis_refinement.py` edge list | axis b flips mask `1<<b`; vertex int 0…63 |
| C3 — big-endian int labels | `rgs-main/src/q6_complex.py::build_q6_complex` (used by most `src/` modules and `tests/test_q6_complex.py`) | axis a flips mask `1<<(5−a)`; vertex = `int(bitstring,2)` |

**Verified relation (NUMERICALLY VERIFIED, exact finite computation).** Let `rev6(x)` reverse the six bits of `x`. Under `rev6`, the edge set and the face set produced by C2 coincide **exactly** with those produced by C3 (192 edges, 240 faces; compared as unordered pairs/quadruples — both comparisons returned `True`). Axis labels are preserved by this relabelling (C2 axis b ↔ C3 axis b). C1 is equivalent to C3 via the natural tuple↔big-endian-int identification. The antipode `j=(1,…,1)` is convention-independent.

**Counts (PROVED in both repos, re-verified).** |V|=64, |E|=192, |F₂|=240. Full cubical complex cell counts (64,192,240,160,60,12,1), total 729 (`audits/rgs_ideal_q6_cubical_chain.py` PASS; matches theorem T114). Graph cycle rank 129; cellular Betti numbers of the 2-skeleton (1,0,111) — PROVED mod-prime rank + chain identity in `rgs-main/docs/Q6_COMPLEX_FORMALIZATION.md` and `tests/test_q6_complex.py` (passed in the 1019-test suite).

**Spectrum (PROVED, both repos).** The graph Laplacian `L_Q6 = 6I − A` on `ℓ²(V)` has eigenvalues `2k` with multiplicity `C(6,k)`, `k=0,…,6` (Cartesian product of six `K₂`'s). Re-confirmed by `tests/test_q6_complex.py`/`test_q6_spectral_audit.py` (rgs) and used as the base operator in theorem file 10.

---

## 5. Correspondence map between the two repositories

| Object class | `theorem` location | `rgs-qlg-quaternion-bridge` location | Bridge status |
|---|---|---|---|
| Q6 vertex/edge/face sets | C1/C2 conventions (§4) | C3 convention + C2 in `rgs_ellis_refinement` | **EXACT** after `rev6` relabelling (§4) |
| Scalar graph Laplacian `L_Q6` | file 10 (`collaborations/pellis/10`), `audits/rgs_ideal_q6_*` | `docs/PELLIS_B…` §2, `q6_hodge_laplacian.py` | **PROVED** identical operator and spectrum |
| Antipodal involution `J`, `j=(1,…,1)` | file 10/11, `rgs_ideal_q6_antipodal.py` | `PELLIS_B` §1, `q6_complex` users | **PROVED** same permutation; `J` central in `Aut`-action on the cube |
| Deck/sheet exchange `τ=σ_x` | file 10 (`S=J⊗σ_x`), file 11 (`S=J⊗τ⊗R`) | `PELLIS_B` `J_V`, `psu_two_sheet_dirac.py`, `pellis_d6_operator_gate.py` | **CONDITIONAL** — see §6.3: the fibre involutions differ |
| Rank-two fibre `C²` | file 11 `H_0=ℓ²(V;C²)`, example links `Q_i∈SU(2)` | `pellis_su2_fibre.py` (`ε=iσ₂` intertwiner `V→V̄`), `PELLIS_B` §3 | **CANDIDATE** — two different fibre involutions, §7.2 |
| Covariant link field `U_e∈SU(2)` | file 11 `A_i(v)`, `audits/rgs_ideal_q6_rank2_connection.py` | `holonomies.py`, `rgs_q6_su2_connection.py`, `rgs_q6_su2_wilson.py` | **NUMERICALLY VERIFIED** on both sides; **no cross-check that the RGS connection satisfies condition (C)** |
| Lorentz links `U_e∈SL(2,ℂ)` | `audits/rgs_q6_link_cartan_feec.py`, `rgs_discrete_cartan_action.py` | `lorentzian_biquaternion_lift.py` (algebraic lift only); `discrete_cartan_geometry.py` uses metric-compatible `U` (different variable set) | **CANDIDATE** — see §7.3 |
| Edge coframe / tetrad | `hermitian_vector` ↔ `R^{1,3}` in `rgs_q6_link_cartan_feec.py` | `discrete_cartan_geometry.py` edge coframes, `discrete_spin_geometry.py` vertex coframes `e_v`, `unified_discrete_action.py` `coframe (64,4,4)` | **CANDIDATE** — three different coframe data models |
| Face holonomy `H_f`, curvature `log H_f` | `rgs_q6_link_cartan_feec.py` (`sl2_log_near_identity`), T101/T104 theorems | `holonomies.py`, `discrete_cartan_geometry.py` (metric-compatible version) | **NUMERICALLY VERIFIED** on both sides, different structure groups |
| Torsion/closure defect `T_f` | `face_torsion` in `rgs_q6_link_cartan_feec.py` | `discrete_cartan_geometry.py` face torsion | **NUMERICALLY VERIFIED** both; equivalence to an Euler–Lagrange residual is **OPEN** |
| Palatini-type action `S_h[e,U]=Σε e∧e∧F` | `link_palatiniaction` in `rgs_q6_link_cartan_feec.py`, `rgs_discrete_cartan_action.py`; **analytic** variation in `rgs_q6_cartan_analytic_variation.py` (post-audit, PR #691) | `unified_discrete_action.py` (different Euclidean prototype, **with analytic gradients**) | **NUMERICALLY VERIFIED** prototype; **not the same action**; analytic gradients now implemented in theorem for its own action (see §1.1) |
| Cubical Whitney product `E∧_hE` on faces; Cartan 3-cochain `D_A(E∧_hE)∈C³(Λ²)`; adjoint `D_A*:C³→C²` | `rgs_q6_cubical_cartan_3cochain.py`, `rgs_q6_cubical_cartan_adjoint.py` (PR #691) | — (no counterpart found in rgs) | **NUMERICALLY VERIFIED** construction; identification with link EL covector **OPEN** |
| Cubical 3+1 pairing `P₄(C,δA)` → link covector `K_e^{pair}`; 2+2 Alexander–Whitney pairing | `rgs_q6_cubical_cartan_4d_pairing.py` (PR #693), `rgs_q6_cubical_cartan_2_2_pairing.py` (PR #695) | — | **NUMERICALLY VERIFIED** conventions; equality `K_e^{pair}=?K_e^{Palatini}` **OPEN** |
| κ7 bigraded two-sheet action `H=I₂⊗(A+I+B²)+τ_x⊗B`; DH order-4 phase on cochains; Q6 Hodge coupling | `dh_q6_kappa7_bigraded_action.py`, `dh_q6_kappa7_q6_hodge_action.py`, `dh_q6_kappa7_joint_intertwiner.py`, `dh_q6_central_phase_operator.py` (PRs #696/#698) | κ7/Eisenstein audits in `src/` (`kappa7*`), DH phase material in Pellis dossiers | **PROVED** finite certificates (positivity `H_±≥19/20 I`, `C₆`-intertwiner); **CANDIDATE** as geometry/action — no field equation derived |
| Cubical FEEC / Whitney–Nédélec gradients | `q4_*` functions in `rgs_q6_link_cartan_feec.py` | `q6_barycentric_fem.py`, `barycentric_cell_action.py`, `q6_whitney_hodge.py`, `q6_geometric_hodge.py` | **EXACT formulas + NUMERICALLY VERIFIED** on both sides |
| Combinatorial/geometric Hodge Laplacians | T137 (real weighted Hodge–Green), `q6_face_cochain_green_kubo` tests | `q6_hodge_laplacian.py`, `q6_geometric_hodge.py`, `q6_whitney_hodge.py` | **NUMERICALLY VERIFIED**; cross-repo spectral comparison **OPEN** |
| Dirac–Kähler / Hodge–Dirac operator | T114 (full 729-cell cubical DK with SU(2) links) | `rgs_q6_su2_connection.py::dirac_kaehler_operator` (1-skeleton version), `discrete_dirac.py`, `dirac_kahler.py` | **NUMERICALLY VERIFIED**; T114 is the degree-complete version — relation between them should be written down explicitly |
| Quaternion bridge `SU(2)↔SO(3)`, quaternions | T063 (proved theorem), `t034_*` representation modules | `quaternions.py`, `su2_lifts.py`, `quaternion_bridge/`, `binary_icosahedral.py`, `quaternionic_branch_junction.py` | **PROVED** standard theorem (T063); rgs implementation **NUMERICALLY VERIFIED** (`test_su2_so3.py` passed) |
| Binary icosahedral `2I`, A5 quotient, S³/2I spectrum | T021–T046 Rumin/torsion/zeta series; `collaborations/pellis/01` | `binary_icosahedral.py`, `representations_2i.py`, `docs/PELLIS_A_2I_SPECTRAL_GEOMETRY.md` | **PROVED** finite-group results on both sides; Pellis A Molien series is the shared object |
| D6/Fibonacci six-orbit ↔ two sheets × three modes | T150 theorem; `audits/rgs_ideal_q6_psu_intertwiner.py`, `joint_spectrum_obstruction` | `fibonacci_d6_channel_intertwiner.py`, `pellis_d6_commutant.py`, `pellis_d6_operator_gate.py`, `docs/PELLIS_C…` | **PROVED** on the six-state orbit only; extension to full Q6 **OBSTRUCTED** (orbit not graph-invariant) |
| PSU / Anti-Twin two-sheet models | `docs/RGS_Q6_TWO_SHEETED_COVERINGS_NCG_WORMHOLE_BRANCHING.md` (taxonomy), `rgs_discrete_cartan_action.py` two-sheet action | `psu_two_sheet_dirac.py`, `rgs_psu_antitwin_qball_bvp.py`, `rgs_psu_qball*_bvp.py`, `docs/PSU_*`, `docs/PELLIS_B §7` | **CANDIDATE/OPEN** — three distinct "two-sheet" meanings documented; no identification proved |
| PRISM product graph | `collaborations/pellis/02`, `docs/` prism notes | `q6_prism_*.py`, `q6_prism_map.py`, `data/prism_fibonacci` | **REFUTED** for naive embedding (§6.6); chain-map/homology variants **NUMERICALLY VERIFIED/OPEN** |
| Refinement / Mosco / continuum limit | T048–T049 programme references; `docs/` monitoring specs | `flat_torus_*`, `mosco_torus.py`, `wilson_refinement.py`, `q6_dyadic_refinement.py`, `rgs_q6_cubical_refinement.py`, `docs/FLAT_TORUS_G6_P1_MOSCO_PROOF.md`, `docs/RGS_MOSCO_CURVED_REFINEMENT_PROGRAM.md` | **PROVED** flat periodic P1 Mosco (rgs, stated hypotheses); **OPEN** curved/Q6/spinorial limit |
| Pellis functions / GSR operator | `collaborations/pellis/04`, `06` | `docs/PELLIS_{A–D}` | **OPEN** — source operator not fully defined (§6.7) |
| Duplicated `src/rgs_q6_*` modules | 10 files in `theorem/src/` (8 shared, 2 theorem-only) | 36 files in `rgs-main/src/` | **DRIFT** — 3 of 8 shared files differ (§7.5) |
| This audit dossier + post-audit update | theorem | `1f6ad112`+`4b7850da` — PR #707 (merged, = `f90cde93`); update PR on `docs/pellis-audit-update-cartan` |
| Analytic Cartan variation + Whitney 3-cochain + adjoint | theorem | `4a44aa2a` — PR #691 (merged) |
| Cubical 3+1 / 2+2 pairings | theorem | `b98e10f1`, `c1813fc8` — PRs #693, #695 (merged) |
| DH phase operator + κ7 bigraded/Hodge/joint-intertwiner actions | theorem | `710d1404`, `ce2a1070` — PRs #696, #698 (merged) |
| Pellis constant audits (GSR, Unity Formula) | theorem | `087467d5`–`e09fd75e` — PRs #692/#694 (merged) |

---

## 6. Candidate bridges, stated precisely

Each bridge below gives: statement, hypotheses, evidence, and epistemic status. Nothing here asserts a new theorem.

### 6.1 B-Q6: the two repositories share the same Q6 complex

**Statement.** The cubical complexes built by `theorem` (conventions C1/C2) and by `rgs-main/src/q6_complex.py` (C3) are isomorphic; explicitly, the edge and face sets agree after the bit-reversal permutation `rev6` of vertex labels, with axis labels preserved.

**Evidence.** Direct set comparison executed in this audit (§2, row 16): 192/192 edges and 240/240 faces equal as unordered sets. Counts and `B1B2=0` are proved on both sides.

**Status.** **NUMERICALLY VERIFIED / EXACT finite** — this is a finite combinatorial identity, not a continuum statement. Consequence: all *combinatorial* results (spectrum, Betti numbers, incidence) transfer verbatim once labels are fixed; all *oriented* statements (signs of `B2` columns, face orientations) must be re-derived under the chosen convention, because orientation conventions differ between `q6_complex.py` (canonical `u<v`, face order `(v,v^a,v^{a,b},v^b)`) and the theorem audits.

### 6.2 B-SPEC: identical scalar spectral data

**Statement.** The positive graph Laplacian `L_Q6` used in theorem file 10 is the same operator (up to the §4 relabelling) as the `L_{Q6}` of `PELLIS_B` §2 and the degree-0 Hodge Laplacian of the rgs cubical complex; spectrum `{2k}`, multiplicities `C(6,k)`.

**Status.** **PROVED** (Cartesian-product spectrum; cited proofs in both repos). This is the strongest exact bridge currently available: it is an *operator identity on a 64-dimensional space*, not an analogy.

### 6.3 B-DECK: two-sheet lifts and the deck-covariance condition

**Statement (theorem side, PROVED — file 11).** On `H_2 = ℓ²(V;C²)⊗C²_sheet` with `L_2 = L_A⊗I_sheet` and `S = J⊗τ⊗R`, `R=σ_x`, the condition

`(C)  A_i(v+j) = R A_i(v) R^{-1}` for all edges

is necessary and sufficient for `[L_A,J_R]=0` and yields an exact 128-dim reducing sector unitarily equivalent to the rank-two covariant Q6 Laplacian. Verified numerically (audit #2) including a deliberately broken edge.

**Statement (rgs side).** `PELLIS_B` §3–4 constructs a *different* two-sheet fibre: `H_fib = ℓ²(V;C²) ⊕ ℓ²(V;C̄²)` with fibre involution built from the **SU(2)-equivariant** intertwiner `c=ε=iσ₂` (`cUc⁻¹=Ū`), vertex exchange `J_V`, and form `L_U = D_U* W D_U ≥ 0`.

**Gap.** The two constructions use **different fibre involutions** (`σ_x` vs `ε=iσ₂`) and **different sheet data** (same `A` on both sheets vs conjugate `Ū` on sheet 2). They are not the same operator. Identifying them requires either (a) a proof that the two reduce to unitarily equivalent operators under a specified gauge choice, or (b) a decision that they are distinct models.

**Status.** Scalar version (file 10): **PROVED**. Rank-two version: criterion **PROVED** algebraically; explicit example **NUMERICALLY VERIFIED**; whether the *actual* RGS/PRISM-motivated connection satisfies (C) is **OPEN** — no code on either side tests deck covariance of the `rgs_q6_su2_connection`/`su2_wilson` link fields. This is the single most concrete next computation (§10, Q1).

### 6.4 B-CARTAN: discrete Cartan/Palatini layer

**What exists (theorem).** `audits/rgs_q6_link_cartan_feec.py` implements: 192 SL(2,ℂ) links, based face holonomies `H_f`, near-identity logarithm `F_f = log H_f`, transported coframe-closure defect `T_f`, a one-point cubical Palatini action `S_h[e,U] = Σ_{60 cells} ∫_C ε_{abcd} e^a∧e^b∧F^{cd}`, and *finite-difference* gradient evaluators `full_coframe_gradient`/`full_link_gradient` (192×4 and 192×6 components). All 15 audit tests pass (row 8). **Post-audit (PR #691):** `audits/rgs_q6_cartan_analytic_variation.py` adds exact forward-mode analytic variation of this action. `docs/RGS_Q6_LINK_CARTAN_FEEC_PROGRAM.md` documents the programme; `docs/RGS_Q6_EXACT_LINK_VARIATION_AND_CARTAN_EQUATIONS.md` gives the exact analytic variation formulas (§2: `δH_f H_f⁻¹ = Ad_P X`, `δΩ = dexp⁻¹_Ω(Y)`) — the remaining ladder steps are tracked in §1.1.

**What exists (rgs).** `src/discrete_cartan_geometry.py` implements a *metric-compatible* connection `U_(v←u)` with vertex metrics `G_v` — a different variable set (no independent coframe 1-cochain, no Palatini action). `src/unified_discrete_action.py` + `unified_discrete_gradients.py` implement a coupled coframe/SU(2)/two-PSU-sheet **Euclidean** action **with analytic directional derivatives** verified against finite differences (`test_unified_discrete_gradients.py`, passed in the 1019-suite). `src/discrete_spin_geometry.py` supplies a Spin(4) frame-alignment connection explicitly *not* claimed to be Levi-Civita or TEGR.

**Gaps (all OPEN at `5dda5d2a`; post-audit status in parentheses).**
1. Analytic (non-finite-difference) gradients of the theorem Palatini action. *(Post-audit: implemented in `rgs_q6_cartan_analytic_variation.py`, PR #691 — gauge covariance verified on one representative 4-cell; all-60-cell matrix check still pending; scope limited to the 80-term Log polynomial.)*
2. Gauge covariance of the *full* gradient arrays; discrete Noether identity. *(Post-audit: partially done — covariance residual 1.3e-15 and vertex Noether contraction verified on the representative cell; full arrays OPEN.)*
3. Equivalence of the link Euler–Lagrange residual with a transported-torsion equation, and of the coframe residual with a discrete Einstein–Cartan equation. *(Post-audit: type audit `RGS_Q6_LINK_EL_VS_FACE_TORSION_TYPE_AUDIT.md` shows `K_e[X]` (edge covector) and `T_f` (face 2-cochain) are different objects — direct identification NOT DEFINED. Correct Cartan 3-cochain `D_A(E∧_hE)` and adjoint `D_A*` implemented; 3+1 (PR #693) and 2+2 (PR #695) pairings give candidate link covectors; equality with `K_e^{Palatini}` remains OPEN.)*
4. Relation between the theorem SL(2,ℂ)-link/Palatini model, the rgs metric-compatible `discrete_cartan_geometry`, and the rgs Euclidean `unified_discrete_action` — three different discrete gravity prototypes with no proved map between them.
5. Any 6D→4D cut-and-project data (projections, window, orientation, volumes, refinement family) — unspecified on both sides.

**Status.** Kinematics (holonomies, torsion defect, gauge laws): **NUMERICALLY VERIFIED** both repos. Variational layer: **NUMERICALLY VERIFIED prototype** (theorem, now with analytic directional derivatives) / **NUMERICALLY VERIFIED with analytic directional derivatives** (rgs, different action). Cartan-side geometric objects (`E∧_hE`, `D_A`, `D_A*`, pairings): **NUMERICALLY VERIFIED constructions** post-#691/#693/#695, not yet tied to the action's EL equations. Cartan equations, full Noether identity, continuum limit: **OPEN**.

### 6.5 B-D6: the Fibonacci/D6 six-orbit two-sheet structure

**Statement.** On the declared six-state orbit, `rgs-main/src/fibonacci_d6_channel_intertwiner.py` gives a proved unitary `Φ: C⁶ → C²_sheet ⊗ C³_mode` with `r²=I⊗C₃`, `r³=σ_x⊗I₃`, `s=I⊗F₃`; theorem T150 proves the same object as a `D₆`-set isomorphism on a six-hexagram Q6 suborbit; `pellis_d6_commutant.py` computes the full commutant (axis ⊕ plane decomposition).

**Obstruction (REFUTED for naive extension).** `audits/rgs_ideal_q6_joint_spectrum_obstruction.py` (PASS) shows the six-state orbit has **zero** internal Q6 edges — it is not a reducing subspace of the Q6 Laplacian, and the joint-spectrum comparison rules out the naive scalar intertwiner on the full space. The D6 result is therefore an *orbit-level* theorem, not a sector of the 64/128-dim operators.

**Status.** Intertwiner: **PROVED** (finite, declared orbit). Full-Q6 extension: **OBSTRUCTED** as stated; any rescue requires a different state space or an induced (non-reducing) construction — **OPEN**.

### 6.6 B-PRISM: Q6 inside the PRISM product

**Statement (rgs, PROVED).** `docs/research/Q6_PRISM_EMBEDDING_OBSTRUCTION.md` + `src/q6_prism_embedding_obstruction.py` + `tests/test_q6_prism_embedding_obstruction.py` (passed): there is **no** injective edge-preserving graph embedding `Q₆ → C₆₄ □ C₆³ □ C₅`; proved via a simple-4-cycle lemma (`n>k` factors ⇒ no embedding). A six-factor product `C₆₄ □ C₆⁴ □ C₅` does admit an induced `Q₆`, but that is a *different* graph.

**Status.** **REFUTED** for the existing PRISM product — a genuine negative theorem. Path-valued homology, chain maps and symmetry obstructions (`q6_prism_{chain_map,path_valued_homology,periodic_obstruction,symmetry_obstruction,exterior_square_map}.py`, all tests passed) are weaker, **NUMERICALLY VERIFIED / OPEN** correspondences, not embeddings.

### 6.7 B-PELLIS: relation to Pellis's operator/functions

**What is reconstructible.** `collaborations/pellis/04` and `06` audit the source preprint: the core expression `P_core(x)=360x⁻²−2x⁻³+(3x)⁻⁵` evaluates *exactly* at `x=φ` to `137.0359991647656393…` — an exact algebraic identity, **not** a derivation of α. The Golden Resonance Operator is **not fully defined** in the source (no complete Hilbert space, domain, normalized basis, or state-selection rule — doc 04 §C.6–C.8). `PELLIS_A` gives the exact `S³/2I` Molien series `M(t)=(1+t³⁰)/((1−t¹²)(1−t²⁰))` and scalar spectrum `λ_l=l(l+2)`, `m_l=(l+1)a_l` — PROVED finite-group result.

**Status.** Any operator intertwiner between the Q6/RGS side and a Pellis operator is **OPEN**, blocked first on a precise definition of the Pellis-side operator (domain, inner product, weights). The five-level correspondence ladder in `collaborations/pellis/06` §1 is the correct epistemic frame: combinatorial → representation → operator → continuum → physical. Current evidence reaches level 2–3 on the six-orbit only.

### 6.8 B-LIMIT: discrete-to-continuum passage

**What exists.** rgs proves flat periodic P1 Mosco convergence (`docs/FLAT_TORUS_G6_P1_MOSCO_PROOF.md`, G-series audits; `flat_torus_*.py`, `mosco_torus.py` — tests passed). Curved Ellis–RGS Mosco is an explicit open programme (`docs/RGS_MOSCO_CURVED_REFINEMENT_PROGRAM.md`). Q6 dyadic/cubical refinement modules exist (`q6_dyadic_refinement.py`, `rgs_q6_cubical_refinement.py` — tests passed) but no spectral/Mosco theorem for the Q6 spine with links, coframes or sheets was found in either repo.

**Status.** Flat scalar case: **PROVED under stated hypotheses** (rgs). Q6-with-gauge, two-sheet, spinorial, or Lorentzian limit: **OPEN**. No spinorial continuum limit or Lorentzian signature recovery is established anywhere in the audited trees.

---

## 7. Incompatibilities, obstructions and defects found

These are reported with the same weight as positive results.

### 7.1 Vertex-label conventions (resolved, but must be fixed in code)

Three conventions (§4). Not an obstruction to the *mathematics* — the complexes are identical — but any future cross-repo code comparison must pass through `rev6` explicitly. **Action item:** adopt `q6_complex.py` (C3) as canonical and document the `rev6` map in any shared audit.

### 7.2 Two different fibre involutions for the two-sheet lift

`R=σ_x` (theorem file 11) vs `c=ε=iσ₂` (rgs `PELLIS_B`/`pellis_su2_fibre.py`). Both are legitimate involutions but they define **different** deck-covariance conditions and different sheet operators (same-`A`-both-sheets vs conjugate-`Ū`-on-sheet-2). **OPEN reconciliation** — see Q2 in §10.

### 7.3 Three different discrete-gravity variable sets

(a) theorem Cartan: independent `E_e∈R^{1,3}` edge coframes + `U_e∈SL(2,ℂ)` links + Palatini action; (b) rgs `discrete_cartan_geometry`: metric-compatible `U` with vertex metrics `G_v` and edge coframes; (c) rgs `unified_discrete_action`: vertex coframes `e_v∈R^{4×4}` + SU(2) links + two PSU sheets, Euclidean. No proved map between any pair. **OPEN.**

### 7.4 Signature-convention mismatch inside the theorem Cartan audit

In `audits/rgs_q6_link_cartan_feec.py`, `hermitian_vector`/`spin_action` realize Minkowski vectors as Hermitian matrices with `det X = t²−x²−y²−z²` — i.e. the invariant form is **mostly-plus** `(+−−−)`. The Palatini contraction, however, raises indices with `ETA=(-1,+1,+1,+1)` — **mostly-minus**. Reproduced numerically (§2 row 17). Either this is a deliberate convention compensated elsewhere, or the action's index raising is inconsistent. **FLAG for author/Pellis confirmation** — it affects the numerical value and sign structure of `S_h` but not the PASS/FAIL of the current tests (which check finiteness, gauge invariance and nonzero variation, not the absolute action value against an independent reference).

By contrast, `rgs-main/src/clifford_qlg.py` explicitly uses `η=diag(−1,+1,+1,+1)` (mostly-minus). So the two repos currently use **opposite Lorentzian signature conventions** in their Clifford/Cartan layers.

### 7.5 Duplicated modules with version drift (`theorem/src/rgs_q6_*`)

`theorem/src/` contains **10** files named `rgs_q6_*`; 8 of them also exist in `rgs-main/src/` (which has 28 further `rgs_q6_*` modules absent from theorem), and 2 are theorem-only (`rgs_q6_d5_gaussian_poisson.py`, `rgs_q6_d5_schur_bessel_bridge.py`). Of the 8 shared files, **5 are byte-identical** and **3 differ**: `rgs_q6_oh_action.py`, `rgs_q6_equivariant_cochains.py`, `rgs_q6_d5_saturated_kernel_bounds.py`. The theorem copies are *older/simpler* versions — e.g. theorem's `rgs_q6_equivariant_cochains.py` lacks the `rgs_icosahedral_q6_intertwiner` dependency present in the rgs version; theorem's `rgs_q6_oh_action.py` is a minimal signed-permutation module while the rgs version reconstructs the O_h action on the actual 64-point seed with hash verification. **Risk:** silent divergence if either copy is edited. **Recommendation (not implemented):** single-source these modules or add a sync check.

### 7.6 Documentation inconsistency in `RGS_Q6_LINK_CARTAN_FEEC_PROGRAM.md`

The status line (§"Status:") and §5–6 describe `full_coframe_gradient`/`full_link_gradient` as available finite-difference evaluators and the Palatini action as implemented; the §7 epistemic table still lists "Complete independent discrete gradients" and "Gauge-covariant link-based Palatini action" as OPEN, and §8 claims the audit "does not claim that the link-based Palatini action … ha già been implemented" — while the same file's code audit *does* implement and test it. The companion spec `RGS_Q6_EXACT_LINK_VARIATION_AND_CARTAN_EQUATIONS.md` resolves the intent (exact gradients OPEN; finite differences are not analytic gradients), but the program doc's register is internally inconsistent. **FLAG** — align the §7 table with §5–6 before external review.

### 7.7 Pre-existing test-suite defects on `theorem/main`

§2.1: 10 collection errors (missing `pandas`; two `SyntaxError`s; two broken imports). The full suite does not run green on `main` as of `5dda5d2a`. Not caused by, and not fixed by, this PR.

### 7.8 Automorphism-group docstring discrepancy (minor)

`rgs-main/src/q6/__init__.py` states `Aut(Q6) = S6 ⋊ C2`; the hypercube graph automorphism group is the hyperoctahedral group `Z2⁶ ⋊ S6` (order 46,080) — `S6 ⋊ C2` (order 1,440) is the rotational symmetry of the *embedded* cuboctahedron/octahedral picture, not the graph automorphism group. **FLAG** for correction; does not affect any test.

### 7.9 Minor naming inconsistency

`audits/rgs_discrete_cartan_action.py::test_q6_has_sixty_four_cells_of_dimension_four` asserts `len(cells)==60` (the correct count `C(6,4)·2²=60`); only the test *name* is wrong. Cosmetic, but worth fixing before external review.

### 7.10 Provenance of RGS embedding data

`PROVENANCE_STATUS.json` marks several arrays UNVERIFIED/RECONSTRUCTED; the geometric 64-point O_h embedding is now hash-verified in-repo (`load_rgs_seed_data`), but results that use the *embedding* (metrics, vierbein, induced distances) remain CONDITIONAL on that provenance chain. Abstract-complex results are unaffected.

---

## 8. Minimal unified theory — formulation and diagram

This section states the *smallest* architecture that is consistent with everything actually present in the two repositories. It is a proposal for discussion, not a claim of truth.

### 8.1 Common definitions (all already implemented somewhere)

- **Complex:** `Q6` cubical complex, canonical convention C3 (`src/q6_complex.py`), with the `rev6` dictionary to C2.
- **Base Hilbert space:** `H⁰ = ℓ²(V) ≅ C⁶⁴`, counting measure. Weighted variants exist (`q6_hodge_laplacian`, induced metric) but no canonical vertex measure is fixed on either side.
- **Fibres:** three candidate ranks — scalar `C`, rank-2 `C²` (SU(2) fundamental), conjugate pair `C²⊕C̄²` (PELLIS_B). The choice is **not yet canonical**.
- **Links:** edge variables `U_e` valued in `SU(2)` (spatial, both repos) or `SL(2,ℂ)` (Lorentzian, theorem Cartan layer). `SU(2)↪SL(2,ℂ)` is the spatial subgroups; no code identifies a given SU(2) field with the spatial part of an SL(2,ℂ) field.
- **Coframes:** three candidate data models (§7.3). A unified theory must pick one or prove the others are its reductions.
- **Involutions:** vertex antipode `J`, sheet exchange `τ`, fibre involution `R`/`c` — with the §7.2 ambiguity explicit.
- **Operators:** scalar `L_Q6`; covariant `D_U`, `L_U=D_U*WD_U`; cubical Hodge–Dirac `D_h=d_h+δ_h` and its SU(2)-covariant version (T114); Dirac–Kähler block `[[0,D*],[D,0]]`; candidate Palatini action `S_h[e,U]`.

### 8.2 Correspondence diagram (objects, not proved equivalences)

```
                 Q6 cubical complex (64,192,240,…,1)         [EXACT, §4]
                 conventions C1/C2/C3 + rev6 dictionary
                              |
        +---------------------+---------------------+
        |                     |                     |
  scalar sector          rank-2 SU(2) sector    Lorentz/Cartan sector
  L_Q6 (PROVED)          D_U, L_U (NUM.VER.)    U∈SL(2,C), E_e, S_h (NUM.VER.)
  two-sheet τ⊕τ          deck condition (C)     T_f, F_f=log H_f/A_f
  (PROVED file 10)       (PROVED criterion,      (NUM.VER. kinematics;
                          OPEN for real links)    equations OPEN)
        |                     |                     |
        +---------- D6 six-orbit intertwiner ------+
              (PROVED on orbit; OBSTRUCTED on full Q6)   [§6.5]
                              |
              Pellis-side operator: UNDEFINED → all bridges OPEN
                              |
              continuum limit: flat-P1 Mosco PROVED (scalar);
              Q6/gauge/spinorial/Lorentzian OPEN
```

### 8.3 Candidate action and discrete equations (as implemented, not as derived)

The only link-based variational object common to the "theorem" side is

`S_h[e,U] = Σ_{C∈Q6^{(4)}} ∫_C ε_{abcd} e_h^a ∧ e_h^b ∧ F_h^{cd}(U)`,

with `F_h` reconstructed from `log H_f` on the 240 square faces and `e_h` a `Q1` cubical interpolant of edge coframes transported to cell bases. Independent variations `G_e = ∂S_h/∂E_e` and `K_e[X] = d/dt S_h(e^{tX}U_e)` are the candidate Euler–Lagrange residuals; the target continuum equations are the vacuum Cartan system `ε_{abcd} e^b∧F^{cd}=0`, `ε_{abcd} e^c∧T^d=0` **only after** a discrete derivation and a refinement theorem — neither exists.

### 8.4 Hypothesized continuum limit (explicit assumptions required)

Any continuum claim requires, at minimum: (i) a refinement family of cubical complexes (dyadic refinement modules exist but no theorem); (ii) a cut-and-project datum `(P_∥,P_⊥,W)` for the 6D→4D reduction — **currently unspecified**; (iii) a choice of fibre rank and involution (§7.2); (iv) a signature convention fixed on both sides (§7.4); (v) Mosco or resolvent convergence of the covariant operators, not just the flat scalar P1 case. Until (i)–(v) are supplied, the correct statement is: *a finite gauge-covariant lattice theory on Q6 exists in prototype form; its continuum limit is undefined.*

### 8.5 Falsifiable predictions / decisive tests (all computable now)

1. **Deck covariance of real links:** compute the SU(2) link field produced by `rgs_q6_su2_connection`/`su2_wilson` (or the vierbein reconstruction) and test condition (C) edge-by-edge. Predicted outcomes: PASS ⇒ file-11 theorem applies to the actual RGS connection; FAIL ⇒ the two-sheet rank-two programme needs a modified involution or a different bundle. **Decisive, cheap, currently undone.**
2. **Analytic vs finite-difference gradients:** implement `dexp⁻¹` per `RGS_Q6_EXACT_LINK_VARIATION_AND_CARTAN_EQUATIONS.md` §2 and compare against `full_link_gradient` at multiple step sizes; then test gauge covariance of the full gradient array and the discrete Noether identity. Any mismatch localizes the bug before any equation is interpreted.
3. **Torsion↔link-equation identification:** derive the incidence-weighted torsion residual and compare with `K_e` on generic configurations; the face defect `T_f` alone is *not* the Euler–Lagrange derivative (spec §5).
4. **Convention audit:** fix the signature mismatch (§7.4) and re-run `link_palatiniaction`; record whether the action value/sign changes — this is a falsifiable check of the current prototype.
5. **Spectral transfer:** compute `spec(L_A)` for the actual RGS connection and compare with the scalar `{2k}` table — any deviation measures the geometric content of the link field.

---

## 9. Epistemic register (summary table)

| # | Statement | Status | Primary evidence |
|---|---|---|---|
| 1 | Q6 complex counts 64/192/240 (+full complex 729) | PROVED / EXACT | both repos; audit rows 8–10 |
| 2 | `L_Q6` spectrum `{2k}`, mult `C(6,k)` | PROVED | both repos; tests passed |
| 3 | Cellular Betti (1,0,111) of 2-skeleton | PROVED (mod-prime rank) | rgs `Q6_COMPLEX_FORMALIZATION.md` |
| 4 | C1/C2/C3 labellings equivalent via `rev6` | NUMERICALLY VERIFIED (exact finite) | §2 row 16 |
| 5 | Ideal-selected scalar intertwiner (64-dim sector) | PROVED | file 10; audit row 1 |
| 6 | Rank-two deck-covariance criterion (C) | PROVED (algebraic) | file 11 |
| 7 | Explicit non-Abelian SU(2) link example satisfying (C) | NUMERICALLY VERIFIED | audit row 2 |
| 8 | Actual RGS/PRISM link field satisfies (C) | **OPEN** | no code tests it |
| 9 | D6/Fibonacci intertwiner on six-orbit | PROVED | T150; rgs `PELLIS_C`; tests passed |
| 10 | Extension of D6 result to full Q6 | **OBSTRUCTED** (orbit not invariant) | audit row 4 |
| 11 | Q6 ↪ existing PRISM product | **REFUTED** | rgs obstruction theorem + test |
| 12 | Face holonomy/torsion kinematics + gauge laws | NUMERICALLY VERIFIED | audit rows 6–8; rgs `discrete_cartan_geometry` tests |
| 13 | Palatini prototype action finite + gauge invariant | NUMERICALLY VERIFIED | audit row 8 |
| 14 | Analytic link/coframe gradients of that action | **PARTIALLY RESOLVED** post-#691 (representative cell; full 60-cell matrix OPEN) | `rgs_q6_cartan_analytic_variation.py`; §1.1 |
| 15 | Gauge covariance of full gradients; discrete Noether | **PARTIALLY RESOLVED** post-#691 (representative cell only) | §1.1; full arrays OPEN |
| 16 | Link EL equation = torsion residual; coframe EL = Cartan eq. | **OPEN — type mismatch proved** (`K_e` covector vs `T_f` 2-cochain); `D_A(E∧_hE)` + pairings exist, `K_e^{pair}=?K_e^{Palatini}` OPEN | `RGS_Q6_LINK_EL_VS_FACE_TORSION_TYPE_AUDIT.md`; PRs #691/#693/#695 |
| 17 | rgs Euclidean `unified_discrete_action` + analytic gradients | NUMERICALLY VERIFIED (different action) | `test_unified_discrete_gradients.py` in 1019-suite |
| 18 | Cubical FEEC identities (`d²=0`, partition of unity, Whitney edge basis) | PROVED formulas + NUMERICALLY VERIFIED | audit row 8; rgs FEM tests |
| 19 | Flat periodic P1 Mosco convergence | PROVED under stated hypotheses | rgs `FLAT_TORUS_G6_P1_MOSCO_PROOF.md` |
| 20 | Curved/Q6/gauge/spinorial/Lorentzian continuum limit | **OPEN** | no theorem found |
| 21 | Pellis/GSR operator definition | **OPEN** (source incomplete) | doc 04 audit |
| 22 | `P_core(φ)` exact value `137.0359991647656…` | PROVED algebraic identity; **not** α derivation | doc 04 |
| 23 | Signature consistency of theorem Palatini contraction | **FLAGGED inconsistency** | §7.4, reproduced |
| 24 | theorem `main` full pytest suite green | **REFUTED as stated** — 10 collection errors pre-exist | §2.1 |
| 25 | `src/rgs_q6_*` copies identical across repos | **REFUTED** — 3 of 8 shared files drifted; 2 theorem-only, 28 rgs-only | §7.5 |
| 26 | Cubical Whitney `E∧_hE`, `D_A(E∧_hE)∈C³`, adjoint `D_A*:C³→C²` (weighted pairing identity) | NUMERICALLY VERIFIED constructions (post-#691); nonzero residual 0.0466 is torsion-side, not EL | §1.1; 54 focused tests pass |
| 27 | κ7 bigraded two-sheet action `H_± = A+(B±½I)²+¾I ≥ 19/20 I` | **PROVED** exact finite positivity certificate; derivation of the action itself **CANDIDATE/OPEN** | PR #698; `test_dh_q6_kappa7_bigraded_action.py` |
| 28 | DH order-4 phase operator on Q6 cochains; κ7 joint intertwiner (`C₆` rep equivalence exact, operator identification obstructed) | PROVED finite rep equivalence; geometry/action coupling **CANDIDATE** | PRs #696/#698 |
| 29 | `K_e^{pair}` (3+1 or 2+2 pairing) equals Palatini link gradient `K_e` | **OPEN** — decisive next computation | PRs #693/#695 |

---

## 10. What Pellis should verify or correct — targeted questions

1. **Q1 (decisive, cheap):** Which link field is the intended physical candidate — the random/near-identity audit links, the `rgs_q6_su2_connection`/`su2_wilson` fields, or the vierbein-derived transport (`src/vierbein/`)? We propose running condition (C) on each and reporting the residuals. Which convention for `R` should be used?
2. **Q2:** File 11 uses fibre involution `R=σ_x`; `PELLIS_B`/`pellis_su2_fibre.py` uses the SU(2)-equivariant `ε=iσ₂` with conjugate sheet `C̄²`. Are these meant to describe the *same* two-sheet bundle? If yes, what is the intertwining unitary? If no, which one carries the intended Pellis correspondence?
3. **Q3:** The D6 six-orbit is proved to be *not* a reducing subspace of `L_Q6`. Is the intended Pellis state space the six-orbit (with its own operator), the full 64-dim scalar space, or the 128/256-dim doubled spaces? The answer determines which of files 10/11 or `PELLIS_B`/`C` is the right baseline.
4. **Q4:** Please confirm or correct the signature convention: theorem's Hermitian realization gives `(+−−−)` while `ETA` and the rgs Clifford module use `(−+++)$ — is the Palatini contraction in `rgs_q6_link_cartan_feec.py` intended to be mostly-minus throughout?
5. **Q5:** For the Cartan programme: is the SL(2,ℂ)-link/Palatini model (theorem), the metric-compatible connection (`discrete_cartan_geometry`), or the Euclidean coframe+SU(2)+PSU action (`unified_discrete_action`) the intended starting point? They are currently three independent prototypes.
6. **Q6:** The Pellis-side "Golden Resonance Operator" is not defined with domain/inner product/weights in the source. Can Pellis supply the precise operator definition (or confirm the `collaborations/pellis/04` reconstruction programme)? Without it, level-3 operator intertwining cannot even be stated.
7. **Q7:** Doc fixes requested: align the §7 epistemic table of `RGS_Q6_LINK_CARTAN_FEEC_PROGRAM.md` with its §5–6 status line; fix the `Aut(Q6)` docstring in `rgs-main/src/q6/__init__.py`; decide single-sourcing for the drifted `src/rgs_q6_*` copies.
8. **Q8:** Should the canonical Q6 convention be C3 (`q6_complex.py`)? If Pellis's own computations use yet another labelling, we will add the dictionary.
9. **Q9 (post-audit, decisive):** The two candidate link covectors — `K_e^{Palatini}` from `rgs_q6_cartan_analytic_variation.py` and `K_e^{pair}` from the cubical 3+1 (`rgs_q6_cubical_cartan_4d_pairing.py`) / 2+2 (`rgs_q6_cubical_cartan_2_2_pairing.py`) pairings — have not been compared. Should the equality be tested first on the representative 4-cell, or is a covariant discrete Stokes/integration-by-parts identity required before any pointwise comparison is meaningful? Also: does Pellis's own discrete Cartan programme use a 3+1 or 2+2 incidence convention?

---

## 11. Exact reproduction instructions

All commands run from the repository root of a clean `origin/main` checkout.

```bash
# --- theorem @ 5dda5d2a ---
cd theorem
python3 audits/rgs_ideal_q6_ideal_intertwiner.py          # PASS
python3 audits/rgs_ideal_q6_rank2_connection.py           # PASS
python3 audits/rgs_ideal_q6_antipodal.py                  # PASS
python3 audits/rgs_ideal_q6_joint_spectrum_obstruction.py # PASS
python3 audits/rgs_q6_two_sheeted_exact_checks.py         # 7 tests OK
python3 audits/rgs_cartan_lorentz_two_sheet.py            # 11 tests OK
python3 audits/rgs_discrete_cartan_action.py              # 10 tests OK (~6 s)
python3 audits/rgs_q6_link_cartan_feec.py                 # 15 tests OK (~25 s)
python3 audits/rgs_ideal_q6_cochain_sectors.py            # PASS
python3 audits/rgs_ideal_q6_cubical_chain.py              # PASS
python3 -m pytest tests/test_rgs_ideal_q6_rank2_connection.py \
    tests/test_rgs_ideal_q6_ideal_intertwiner.py \
    tests/test_rgs_ideal_q6_antipodal.py \
    tests/test_rgs_ideal_q6_joint_spectrum_obstruction.py \
    tests/test_rgs_ideal_q6_cochain_sectors.py \
    tests/test_rgs_ideal_q6_cubical_chain.py \
    tests/test_rgs_ideal_q6_psu_intertwiner.py \
    tests/test_q6_discrete_cartan.py \
    tests/test_q6_se3_cartan_bianchi.py \
    tests/test_q6_lorentzian_sl2c_cartan.py -q             # 19 passed
python3 -m pytest tests/test_q6_quaternionic_clifford_dirac.py \
    tests/test_q6_cubical_hodge_spectral_products.py \
    tests/test_q6_lorentzian_4d_cut_project.py \
    tests/test_q6_gl2_affine.py tests/test_q6_barycentric_gradient_bridge.py \
    tests/test_q6_affine_walsh_mixing.py -q                # 32 passed
python3 -m pytest tests/test_t149_dodecahedron_feec_hodge.py \
    tests/test_dodeca_icosa_q6_chain_homology.py \
    tests/test_q6_qlg_dirac_intertwiner.py \
    tests/test_q6_qlg_dirac_lorentz_chirality.py -q       # 18 passed
# Full suite: see §2.1 — 10 pre-existing collection errors on main.

# --- post-audit additions on theorem main @ f90cde93 (PRs #691/#693/#695/#696/#698) ---
cd theorem   # at f90cde93 or later
PYTHONPATH=. python3 -m audits.rgs_q6_cartan_analytic_variation   # directional derivative + gauge covariance
PYTHONPATH=. python3 -m audits.rgs_q6_cubical_cartan_3cochain      # 160 cells, torsion-side residual
python3 -m pytest tests/test_rgs_q6_cartan_analytic_variation.py \
    tests/test_rgs_q6_cubical_cartan_3cochain.py \
    tests/test_rgs_q6_cubical_cartan_adjoint.py \
    tests/test_rgs_q6_cubical_cartan_4d_pairing.py \
    tests/test_rgs_q6_cubical_cartan_2_2_pairing.py \
    tests/test_dh_q6_kappa7_bigraded_action.py \
    tests/test_dh_q6_kappa7_q6_hodge_action.py \
    tests/test_dh_q6_kappa7_joint_intertwiner.py \
    tests/test_dh_q6_central_phase_operator.py \
    tests/test_pellis_constant_audits.py -q                        # 54 passed (~50 s)
python3 audits/pellis_constant_audits.py --json                   # dependency-free GSR/Unity checks

# --- rgs-qlg-quaternion-bridge @ 7842c60 ---
cd rgs-qlg-quaternion-bridge
python3 -m pytest tests/ -q                                # 1019 passed, 6 subtests (~17 min)
# Targeted subsets actually run:
python3 -m pytest tests/test_discrete_cartan_geometry.py tests/test_discrete_cartan_core.py \
    tests/test_holonomies.py tests/test_cartan_refinement_consistency.py \
    tests/test_pellis_d6_commutant.py tests/test_pellis_d6_operator_gate.py \
    tests/test_pellis_su2_fibre.py tests/test_psu_two_sheet_dirac.py \
    tests/test_q6_complex.py tests/test_discrete_spin_geometry.py tests/test_su2_so3.py \
    tests/test_dirac_kahler.py -q                          # 87 passed
python3 -m pytest tests/test_q6_hodge_laplacian.py tests/test_q6_geometric_hodge.py \
    tests/test_q6_whitney_hodge.py tests/test_rgs_q6_hodge_spectral_theorem.py \
    tests/test_q6_prism_chain_map.py tests/test_q6_prism_embedding_obstruction.py \
    tests/test_q6_prism_path_valued_homology.py tests/test_q6_prism_periodic_obstruction.py \
    tests/test_q6_prism_symmetry_obstruction.py tests/test_q6_prism_exterior_square_map.py \
    tests/test_kathara_q6_chain_map.py tests/test_kathara_q6_nondegenerate_chain_map.py \
    tests/test_rgs_q6_su2_connection.py tests/test_rgs_q6_su2_wilson.py \
    tests/test_rgs_q6_equivariant_cochains.py tests/test_q6_2i_intertwiners.py \
    tests/test_rgs_icosahedral_q6_intertwiner.py \
    tests/test_rgs_q6_d5_sphere_intertwiner.py -q          # 84 passed
```

Environment: Python 3.10.12, numpy 2.2.6, scipy 1.15.3, pytest 9.2.0. `theorem` needs only numpy/scipy/pytest for the audited paths; `pandas`-dependent tests error at collection (pre-existing). `rgs-main` CI uses Python 3.12 with `numpy pytest scipy sympy` (`.github/workflows/tests.yml`).

---

## 12. Traceability appendix — key commits

| Item | Repository | Commit / PR |
|---|---|---|
| Pellis dossier files 01–11 (incl. files 10, 11) | theorem | `24b319c6` — PR #689 (merged) |
| Cartan/FEEC program + exact-variation spec + two-sheeted taxonomy + link audit | theorem | `5dda5d2a` — PR #688 (merged, = audited HEAD) |
| Ideal intertwiner fix / joint-spectrum obstruction | theorem | `b769067e`, `c740f257` (2026-12-02) |
| Scalar U(1) transfer operator port | theorem | `4476655b` (2026-11-09) |
| Q6 complex formalization | rgs | `d566eda` — PR #15 |
| SU(2) holonomy gauge covariance | rgs | `c570cab` |
| Coupled Q6 action + analytic gradients | rgs | `0a0c12d` (PR #46), `82ba5b4` (PR #50) |
| Pellis A–D dossiers + D6 intertwiner | rgs | `4eb160d` (PR #223), `3528fdc` (PR #224), `ca0ff9d` (PR #225) |
| Q6↛PRISM obstruction theorem | rgs | `37ad631` — PR #208 |
| Möbius Pin+ lift | rgs | `51fda8b` — PR #198 |
| Quaternionic branch junction / biquaternion lift | rgs | `ab1e41c` — PR #241 |
| Discrete Cartan implementation note | rgs | `ab1e41c` — PR #241 |

*End of audit. This document reports evidence; it does not certify a unified theory.*
