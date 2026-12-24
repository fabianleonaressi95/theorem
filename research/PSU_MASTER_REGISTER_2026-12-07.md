# PSU / Anti-Twin — Master scientific register and recovery map

**Snapshot:** 7 December 2026  
**Canonical repository:** [theorem](https://github.com/fabianleonaressi95/theorem)  
**Source archive:** [biverse](https://github.com/fabianleonaressi95/biverse)  
**Scope:** recover, index and connect the existing Planck Spherical Unit (PSU) / Anti-Twin research material without silently upgrading hypotheses to theorems.

> **Scientific-status rule.** A statement is not promoted because it appears in a manuscript, archive name, numerical output, diagram or chat. Every entry must distinguish (i) exact proof, (ii) reproducible finite numerical audit, (iii) conditional/model-dependent result, (iv) conjecture or physical interpretation, and (v) unresolved or negative result. No item in this register establishes the physical existence of PSU/Anti-Twin objects, a traversable wormhole, or emergent gravity.

## 1. Canonical model vocabulary to preserve

The working PSU construction uses two sectors called **PSU** and **Anti-Twin**, with a proposed sheet-exchange operation. The intended geometric picture is two complementary sectors joined at a candidate throat. The following conventions are retained as the programme's working hypothesis, not as a derived spacetime solution:

- radial label (l<0): PSU sheet;
- radial label (l>0): Anti-Twin sheet;
- (l=0): candidate matching/throat surface;
- (g^{\pm}=g^{c}\pm g^{r}): common/relative decomposition;
- independent coframes and independent Lorentz connections are retained unless a specific branch proves otherwise;
- sheet exchange, antipodal inversion, spatial rotation, time reversal and charge conjugation are distinct transformations and must not be identified without an explicit representation map.

The more specific “two Minkowski cones / wormhole throat” interpretation remains a geometric/physical hypothesis until a metric, field equations, matching data, causal structure and regularity proof are supplied. Do not insert a guessed toroidal metric or lapse into the canonical model.

## 2. High-confidence existing mathematical foundations

### 2.1 Q6 finite combinatorics

The six-cube has 64 vertices, 192 edges and 240 square faces. Its full cubical cell counts are
`(64, 192, 240, 160, 60, 12, 1)`.
These are exact combinatorial facts for the six-cube, not by themselves a PSU spacetime ontology.

- [PR #1082 — exact Hodge audit for 2- and 3-cochains](https://github.com/fabianleonaressi95/theorem/pull/1082), currently open/draft in this snapshot. It records coboundary ranks `(63,129,111,49,11,1)`, Betti numbers `(1,0,0,0,0,0,0)`, and finite unit-weight Hodge spectra in degrees 2 and 3. CI must be checked before calling the repository tests passed.
- [Q6 cubical Hodge spectral products](Q6_CUBICAL_HODGE_SPECTRAL_PRODUCTS_2026-12-01.md) and its theorem/audit crosswalk are the prior finite spectral foundation.
- The six-cube and its graph are carriers for discrete mathematics. A Lorentzian continuum requires a separate refinement, reconstruction, signature and convergence argument.

### 2.2 Two-sheet action and canonical analysis

- [S011 — FDT density-cone / Riemann–Cartan / Kathara–Maxwell candidate action](../theorems/S011-fdt-density-cone-riemann-cartan-kathara-maxwell.md), merged in [PR #210](https://github.com/fabianleonaressi95/theorem/pull/210).
- [P3 — two-sheet Einstein–Cartan action](P3_TWO_SHEET_EINSTEIN_CARTAN_PSU_ANTITWIN_2026-12-03.md): independent coframes and Lorentz connections, candidate wedge interaction, formal first variations and exchange-symmetry conditions. The torsionful ghost/constraint analysis and physical interpretation remain open.
- [PSU–Anti-Twin Einstein–Cartan–Maxwell–scalar throat dossier](PSU_ANTITWIN_EINSTEIN_CARTAN_MAXWELL_SCALAR_THROAT_2026-12-09.md): reproduces the published one-sheet conformal-scalar/torsion action and Maxwell sector; separates exact reference equations from the proposed two-sheet extension, throat matching, charge-exchange and stability obligations. Companion to P3 and T235, not a physical PSU existence claim.
- [P3.1 — canonical 3+1 torsionless bimetric branch](P3_1_CANONICAL_3PLUS1_TORSIONLESS_BIMETRIC_BRANCH_2026-12-03.md): conditional result on the declared torsionless symmetric-vierbein branch; not a proof for the general torsionful theory.
- [P3.2 — relative-Lorentz and ADM bimetric constraint audit](P3_2_RELATIVE_LORENTZ_AND_ADM_BIMETRIC_CONSTRAINT_AUDIT_2026-12-03.md): distinguishes symmetric-vierbein conditions from primary/secondary scalar constraints and records open closure requirements.
- [Q6 two-sheet geometric ZPE finite spectral audit](../docs/Q6_GEOMETRIC_ZPE_TWO_SHEETS.md), associated with [PR #682](https://github.com/fabianleonaressi95/theorem/pull/682). Finite spectral evidence only; not a vacuum-energy or physical-sheet derivation.

### 2.3 Discrete Cartan / coframe-connection separation

- [Discrete Cartan Q6–PSU–Anti-Twin construction proposal](DISCRETE_CARTAN_Q6_PSU_ANTITWIN_CONSTRUCTION_PROPOSAL_2026-11-27.md): candidate discrete Lorentz links, edge coframes, face holonomy and transported coframe closure. It explicitly requires a 4D refinement family; Q6 alone is not a 4D spacetime mesh.
- Curvature holonomy and discrete torsion/closure defect are separate observables. The discrete Bianchi identities and continuum consistency remain proof obligations.

### 2.4 Integrated source review and validation queue

- [PSU–Anti-Twin / FDT–LQG / induced-gravity dossier](PSU_ANTITWIN_FDT_LQG_SAKHAROV_PARASTATISTICS_2026-12-03.md): source-grounded integration of FDT, LQG, Einstein–Cartan, induced gravity and quantum statistics. It is an integrative research dossier, not a new physical theorem.
- [P1–P10 validation register](../open-problems/PSU_ANTITWIN_FDT_LQG_VALIDATION_2026-12-03.md): source recovery, ontology, two-sheet constraints, Lorentzian continuum, statistics, SUSY, induced action, throat regularity, empirical map and spectral convergence.
- [Dirichlet–Mosco polar-curvature bridge / PR #1081](https://github.com/fabianleonaressi95/theorem/pull/1081): distinguishes scalar nested-Q1 Mosco convergence from the still-open gauge-covariant link forms and curvature-kernel limit. It does not establish a seven-dimensional continuum PSU throat.
- [188D recovery manifest](../reports/RECOVERY_MANIFEST.md): contains the recovered-coordinate replay and important negative results. In particular, the unprojected geometry-generated 64-space was not identified with `Im(P_G)`; projected-polar commutation is construction-induced, not independent geometric evidence. Do not discard these obstructions.

## 3. Current research leads recovered from conversations — not yet promoted

These items are preserved because they were explicitly raised in the research discussions. Their source calculations, exact definitions and reproducible artifacts must be attached before they can be classified above “research lead”.

| Lead | Recovered content | Current status / required recovery |
|---|---|---|
| Two-sheet throat | PSU for (l<0), Anti-Twin for (l>0), matching at (l=0), (g^{\pm}=g^c\pm g^r) | Working ansatz only. Recover the exact metric/coframe and boundary data; derive field equations and regularity. |
| Rotation and flattening | Investigate rotational deformation / oblateness and its relation to the two sheets | Research question. Recover the exact energy functional, angular momentum constraint, shape variables and derivation; do not reuse an unverified capillary-drop formula as a PSU law. |
| H3/Q6 sector | Eigenvalues ({2,-1,-1}), traces 360 and −2, and a fifth-harmonic observation were called out in the 7-Dec discussion | Numerical/algebraic claim awaiting original script, basis, normalization, operator and exact trace convention. |
| Golden / mixed sectors | A (sqrt5) feature in one sector and a factor 7 in mixed hexagram modes; preserve the (7\times7=49) mixed sector in (64=1+7+7+49) | Structural observation / conjectural bridge. Recover the actual decomposition and prove any representation-theoretic statement; do not infer a physical constant from the counts. |
| Rotational transformation | Tensor/correlation transformation, PSU–Anti-Twin exchange and antipodal action were being disentangled | Recover complete five-component transformation and covariance tests. Spatial rotation, sheet exchange and antipodal map remain separate. |
| Curvature kernel | Recent audit reported near-zero (	au_k) deviations and an obstruction concentrated in (E_7), with (E_5) separately correctable | Preserve as an audit result only after linking its exact script, data, commit and report. Do not merge distinct residuals from successive audits. |
| Gauge-covariant antipodal intertwiner | FEEC/Hodge–Dirac antipodal identity failed for the tested transformation law, while flat-case commutation and (J^2=I) passed | Negative result / unresolved construction. Preserve the failed identity and exact operator conventions. |
| Dirichlet eta / Mosco | User asked whether Dirichlet eta calculations connect to Mosco convergence | The eta function is not itself a Dirichlet form. A possible bridge must pass through self-adjoint operators, resolvent/eigenvalue convergence and spectral traces; see PR #1081. |


## 3A. Janus / Jean-Pierre Petit — dedicated comparison dossier

This branch preserves a prior research decision from 26–27 October 2026: proceed in the order **A → B → C**:
- **A — Hassan–Rosen / TEGR base:** establish a mathematically controlled bimetric or teleparallel starting point before introducing PSU-specific couplings.
- **B — explicit torsional invariant:** write the torsion scalar/invariant and its variation explicitly; do not use “torsion” as a verbal analogy.
- **C — full Dirac constraint audit:** identify primary and secondary constraints, their Poisson-bracket closure, and the propagating degrees of freedom. Ghost freedom is not inferred from a plausible action.

The earlier comparison already recorded the standard Hassan–Rosen FLRW ratio variables
`y=a_-/a_+`, `r=N_-/N_+`, and the elementary-symmetric-polynomial combinations
`e_n={1, r+3y, 3ry+3y^2, 3ry^2+y^3, ry^3}`.
A torsional deformation, `Q_0`, a ghost-free extension and a bounce were explicitly left unproved. The prior discrete spectral branch also reported `H_h=[[M_+,Q],[Q†,-M_-]]`, `A_h=D_h†D_h`; the bound `H_h^2≥m^2I` was valid only in the scalar equal-mass case. The reported `λ_inf=0.044359` (uncoupled), `0.044114` (coupled) and candidate `ω=0.4825−0.0074i` were unvalidated numerics, not PSU theorems.

### Historical precision: Sakharov

Do not cite the famous 1967 paper *Violation of CP invariance, C asymmetry, and baryon asymmetry of the Universe* as if that paper itself proposed the twin-universe construction. Its primary subject is baryogenesis and CP violation. The twin/many-sheet cosmological ideas are associated with Sakharov's later work (including 1979–1980 papers) and his 1991 reviews, including *Cosmological models of the Universe with reversal of time's arrow* and *Many-sheeted models of the Universe*. The 2024 Janus article itself discusses a 1967–1980 sequence. Cite the exact Sakharov source relevant to each historical claim.

### Primary Janus sources to examine

1. Petit, d’Agostini & Debergh, *Physical and Mathematical Consistency of the Janus Cosmological Model* (Progress in Physics, 2019). Treat as the authors' formulation and response, not independent validation: [source PDF](https://www.jp-petit.org/papers/cosmo/2019-Progress-in-Physics-1.pdf).
2. Michea, Petit, Debergh & d’Agostini, *Bimetric models* (2020): [source PDF](https://www.jp-petit.org/papers/cosmo/2020-bimetric-models.pdf).
3. Petit, Margnat & Zejli, *A bimetric cosmological model based on Andreï Sakharov’s twin universe approach*, Eur. Phys. J. C 84, 1226 (2024), DOI [10.1140/epjc/s10052-024-13569-w](https://doi.org/10.1140/epjc/s10052-024-13569-w), arXiv [2412.04644](https://arxiv.org/abs/2412.04644). This is peer-reviewed publication of the Janus bimetric cosmological model.
4. Petit & Zejli, *Janus Cosmological Model: Mathematically & Physically Consistent* (2024 preprint): [source PDF](https://www.jp-petit.org/papers/cosmo/2024-CITV-Zejli.pdf).
5. Petit, *Physical and Mathematical Inconsistency of T. Damour’s Criticisms of the Janus Cosmological Model*, J. Modern Physics 17 (2026), DOI [10.4236/jmp.2026.1711064](https://doi.org/10.4236/jmp.2026.1711064). This is a later author rebuttal; it does not erase the need for an independent audit.
6. Damour's criticism is reproduced/discussed in the 2019 Janus material; inspect the original IHES text directly and compare equation by equation with the 2026 rebuttal. Do not treat either side's account of the dispute as a substitute for checking the identities.

### Comparison questions — Janus versus PSU

- Are the two metrics defined on one common manifold or on two separate sheets? What is the precise map between them?
- Which metric governs each matter species, photon propagation, and test-particle geodesics?
- Are the interaction tensors obtained by variation of one common action? Are both covariant divergences compatible with their own Bianchi identities?
- Is energy-momentum conservation local in each sector, or only a generalized/global balance law? State the exchange current explicitly.
- Does the Newtonian limit reproduce the claimed same-sign attraction / opposite-sign repulsion without runaway motion, including extended bodies and test particles?
- Are the equations valid beyond dust/pressureless or weak-field approximations? Check the pressure terms and interior solutions, not only exterior Schwarzschild regions.
- What is the status of perturbative stability, scalar/vector/tensor modes, Hamiltonian constraints, and possible ghosts?
- Which observational claims are quantitative predictions with likelihoods/systematics, and which are qualitative interpretations of voids, the Dipole Repeller, early galaxies or lensing?

### Non-negotiable distinction

Janus's positive/negative-mass interaction model is not equivalent to the Boyle–Finn–Turok CPT construction. CPT pairing across a conformal Big-Bang surface does not itself imply negative gravitational mass, two interacting metrics, or a traversable throat. Hassan–Rosen ghost-free bimetric gravity is a third, distinct mathematical framework. The PSU two-sector ansatz must be compared separately to all three.

### PSU-specific bridge already present

The 7 December 2026 PSU–TEGR bridge (commits `7f7d7cfa` and `b12f3368`, document `docs/research/psu_tegr_unified_bridge.md`) records:
- oriented antipode `A_1=-P`, `A_1^2=I`, `A_1^T M_1 A_1=M_1`, and `[A_1,L_1]≈3.9×10^{-16}`;
- two triplets at `λ=12/7` (odd) and `λ=24/13` (even), with reported PSU↔HW cross-talk around `10^{-14}`;
- a common/relative mapping that was falsified in the tested construction;
- a frame-dragging coupling to one parity sector.
The antipodal symmetry statements are finite algebraic/numerical results under their stated definitions. Triplets→TEGR contorsion and left/right gauge fields remain ansätze; a Lorentzian metric, black/white-hole interpretation and null-energy-condition analysis remain open.

### Current Janus status in this register

**LITERATURE-ESTABLISHED:** the 2024 EPJC Janus bimetric paper exists and is peer-reviewed; the 2019 and 2024 author papers and 2026 rebuttal exist.
**PRIOR USER RESEARCH DECISION:** A→B→C protocol above.
**OPEN:** independent reproduction of the Janus field equations, action variation, both Bianchi/divergence identities, Newtonian limit, FLRW solution, perturbation/Dirac constraints, and direct mapping (if any) to PSU.
**NOT CLAIMED:** Janus is correct or incorrect as a whole; PSU derives Janus; PSU has a physical negative-mass sector; or any bimetric branch is ghost-free without the full constraint proof.

## 4. PSU archive bundles in biverse

The following source packages exist in the canonical [biverse/bundles](https://github.com/fabianleonaressi95/biverse/tree/main/bundles) archive. The names are preserved exactly. This register does **not** claim that their binary contents have been extracted, independently replayed or fully mapped to theorem cards. Each bundle must be unpacked in a controlled recovery pass, with a SHA-256 manifest, source inventory, code/data separation and a result-by-result crosswalk.

| Archived package | Recovery target |
|---|---|
| [A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip) | A13 source, data, audit and QLG provenance |
| [A14_RGS_PSU_QLG_JACOBIAN_BUNDLE.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/A14_RGS_PSU_QLG_JACOBIAN_BUNDLE.zip) | A14 Jacobian reconstruction and audit |
| [RGS_Giacosa_Twins_AntiTwins_PSU_bridge.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_Giacosa_Twins_AntiTwins_PSU_bridge.zip) | Giacosa/twins/Anti-Twins source bridge |
| [RGS_PSU_ANTITWIN_DOUBLE_TORUS_NAVIER_STOKES.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_ANTITWIN_DOUBLE_TORUS_NAVIER_STOKES.zip) | Double-torus / Navier–Stokes model and assumptions |
| [RGS_PSU_ANTITWIN_DOUBLE_TORUS_NAVIER_STOKES_FULL.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_ANTITWIN_DOUBLE_TORUS_NAVIER_STOKES_FULL.zip) | Full variant; compare against preceding package |
| [RGS_PSU_AUDIT_TRANSPARENT_v0_1.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_AUDIT_TRANSPARENT_v0_1.zip) | Transparent audit source and provenance |
| [RGS_PSU_AntiTwin_dynamic_bundle_variational_action.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_AntiTwin_dynamic_bundle_variational_action.zip) | Dynamic action, variations and constraints |
| [RGS_PSU_AntiTwin_next_audit.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_AntiTwin_next_audit.zip) | Follow-up audit; compare versions and residuals |
| [RGS_PSU_AntiTwin_sector_decomposition.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_AntiTwin_sector_decomposition.zip) | Sheet/sector decomposition and transformation laws |
| [RGS_PSU_AntiTwin_tangent_audit.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_AntiTwin_tangent_audit.zip) | Tangent-space and geometry-map audit |
| [RGS_PSU_ER_EPR_bridge_bundle.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_ER_EPR_bridge_bundle.zip) | ER=EPR source claim, map and limitations |
| [RGS_PSU_Einstein_Maxwell_unification_bundle.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_Einstein_Maxwell_unification_bundle.zip) | Einstein–Maxwell candidate action and derivation |
| [RGS_PSU_HESSIAN_FORENSIC_AUDIT.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_HESSIAN_FORENSIC_AUDIT.zip) | Hessian, rank, nullspace and stability checks |
| [RGS_PSU_OH_K0_AUDIT.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_OH_K0_AUDIT.zip) | (O_h), (K_0) and geometric intertwiner provenance |
| [RGS_PSU_RECONSTRUCTION_COMPLETE.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_RECONSTRUCTION_COMPLETE.zip) | Reconstruction scripts and completion claims to re-audit |
| [RGS_PSU_UNIFIED_AUDIT.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_UNIFIED_AUDIT.zip) | Unified audit package; map included sub-audits |
| [RGS_PSU_alignment_K0_audit.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_alignment_K0_audit.zip) | Alignment and basis-dependence checks |
| [RGS_PSU_analytic_MK_GK_bundle.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_analytic_MK_GK_bundle.zip) | Analytic MK/GK calculations and hypotheses |
| [RGS_PSU_closed_linearization_bundle.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_closed_linearization_bundle.zip) | Closed linearization and mode decomposition |
| [RGS_PSU_coupling_canonical_closure.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_coupling_canonical_closure.zip) | Coupling and canonical closure calculations |
| [RGS_PSU_current_jacobian_bundle.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_current_jacobian_bundle.zip) | Current/Jacobian derivation and conservation checks |
| [RGS_PSU_exact_intertwiner_repair_bundle.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_exact_intertwiner_repair_bundle.zip) | Exact intertwiner repair; distinguish algebraic extension from geometric map |
| [RGS_PSU_exact_parity_intertwiner_audit_bundle.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_exact_parity_intertwiner_audit_bundle.zip) | Parity/sheet-exchange intertwiner and exact tests |
| [RGS_PSU_geometric_intertwiner_package.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_geometric_intertwiner_package.zip) | Geometry-derived intertwiner and coordinate provenance |
| [RGS_PSU_inter_sheet_torsion_derivation.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_inter_sheet_torsion_derivation.zip) | Inter-sheet torsion derivation and independent-connection assumptions |
| [RGS_PSU_original_X_actual_audit.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_original_X_actual_audit.zip) | Original (X_{Oh}) geometry and replay against archived matrices |
| [RGS_PSU_parity_preserving_GK_audit_bundle.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_parity_preserving_GK_audit_bundle.zip) | Parity-preserving GK construction and tests |
| [RGS_PSU_supertrace_GK_current_jacobian_audit_bundle.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_supertrace_GK_current_jacobian_audit_bundle.zip) | Supertrace/GK/current/Jacobian chain and sign conventions |
| [RGS_PSU_two_seas_dynamic_AntiTwin_exchange.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_two_seas_dynamic_AntiTwin_exchange.zip) | Two-sea dynamic sheet exchange and equations |
| [RGS_PSU_two_seas_joint_covariant_dynamics.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_two_seas_joint_covariant_dynamics.zip) | Joint covariant dynamics, conservation and covariance |
| [RGS_PSU_viscosity_kirchhoff_bundle.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/RGS_PSU_viscosity_kirchhoff_bundle.zip) | Viscosity/Kirchhoff model and constitutive assumptions |
| [rgs_psu_scattering_audit.zip](https://github.com/fabianleonaressi95/biverse/blob/main/bundles/rgs_psu_scattering_audit.zip) | Scattering audit, channels and reproducibility |

## 5. Existing PRs and dependencies to preserve

- [PR #210](https://github.com/fabianleonaressi95/theorem/pull/210): S011 candidate action (merged).
- [PR #682](https://github.com/fabianleonaressi95/theorem/pull/682): Q6 two-sheet ZPE finite spectral audit (existing foundation; do not duplicate).
- [PR #1081](https://github.com/fabianleonaressi95/theorem/pull/1081): Dirichlet–Mosco / polar-curvature bridge (open at this snapshot).
- [PR #1082](https://github.com/fabianleonaressi95/theorem/pull/1082): exact Q6 Hodge audit for 2- and 3-cochains (open draft at this snapshot).

Older PSU-related PRs #675/#678 and other merged records should be checked against the live PR/commit state before being described as open or merged; this register does not infer their current state from old conversation summaries.

## 6. Required recovery protocol for every bundle or chat-derived result

1. Preserve the original archive and compute SHA-256 before extraction.
2. Extract into a clean, versioned staging directory; record file paths, sizes, types and hashes.
3. Identify source code, raw data, generated output, notebooks, manuscripts and third-party material separately.
4. Re-run scripts from a clean environment; record Python/dependency versions, command line, random seeds and platform.
5. Compare outputs with archived reports. Explain every discrepancy; never overwrite a failed or superseded result.
6. Create one focused research note per distinct mathematical claim and one audit script/test where reproducibility is possible.
7. Link each note to exact source bundle members, commits, theorem cards and dependencies.
8. Keep failed tests, negative results, basis caveats and missing-input warnings in the register.
9. Update the status only after the stated promotion criterion is met.

## 7. Promotion labels

Use these labels consistently:

- **PROVED-EXACT:** complete derivation over stated assumptions, with proof or exact certificate.
- **VERIFIED-FINITE:** reproducible finite computation with explicit input, algorithm and tolerance; not a continuum or physical proof.
- **CONDITIONAL:** valid only under listed assumptions/branch/domain.
- **MODEL / PHENOMENOLOGY:** chosen constitutive or effective model; calibration and validation separate.
- **CONJECTURE / PHYSICAL HYPOTHESIS:** proposed interpretation or correspondence.
- **OPEN:** unresolved derivation or validation gate.
- **NEGATIVE / OBSTRUCTION:** a tested claim failed or a counterexample/obstruction was found; retain it as a result.

## 8. Immediate work queue

See [PSU recovery backlog](PSU_RECOVERY_BACKLOG_2026-12-07.md). The first priority is bundle extraction and source-to-result crosswalk, followed by recovery of the H3/Q6 fifth-harmonic and rotational-deformation source calculations. No new PSU “unified law” should be written until these provenance gates are closed.
