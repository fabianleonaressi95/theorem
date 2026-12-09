# Cross-repository theorem and law coverage ledger

**Audit date:** 5 December 2026 (register rebuild follow-up)  
**Primary repository:** `fabianleonaressi95/theorem`, source main snapshot `ce9d49c101b80774f4dd7f75b00761f83a56c5da`  
**Companion repository:** `fabianleonaressi95/rgs-qlg-quaternion-bridge`, main snapshot `7842c60ff2cf6ce5554fe6d6c528355545293489`  
**Article branch:** `paper/q6-discrete-laws-synthesis-2026-12-04`  
**Register rebuild branch:** `fix/regenerate-theorem-register-2026-12-05` (PR pending)

## 1. Canonical corpus layers — do not conflate their counts

| Layer | Snapshot count | Meaning |
|---|---:|---|
| Primary theorem files | 311 | Live Markdown cards under `theorems/` in primary main |
| Primary generated master register | 311 unique paths on rebuild branch | 27 previously missing paths added; main awaits merge |
| Companion formal suite | 51 | S01–S51 formal records in one canonical document plus a separate evidence matrix |
| Companion master catalogue | 14 | Curated summary entries; overlaps the suite and primary theorem corpus |
| Companion dependency graph v5 | 420 nodes / 804 edges | Historical 27-November graph snapshot; its primary count is stale and its provisional edges are not proofs |

The 311 + 51 + 14 figures are **not** 376 independent theorems. The 14 catalogue entries are an overlapping summary layer. The S01–S51 suite has its own IDs and evidence paths. The 27 primary cards formerly absent from the register remain first-class records and are now included on the rebuild branch.

The companion graph v5 records 284 primary records, 51 suite records, 14 catalogue entries, 306 unique dependency declarations, 101 ambiguous dependency tokens and 3 unresolved tokens. Those 306 arrows were explicitly imported as unreviewed/provisional, not as proof implications. The graph's own 27-November audit therefore must be refreshed against the current 4-December primary tree; do not use its old 280/284 counts as current totals.

## 2. Source and status policy

- Preserve repository namespace, full file path and original record ID. Reused display IDs such as T146–T170 are not unique keys; the full filename is.
- Companion suite status and evidence fields are copied from the formalization/evidence matrix. A listed test path means only that the path exists in the source snapshot; it is not a current CI pass.
- Companion catalogue labels (PROVEN, EXACT_FINITE, NUMERIC, MODEL, CANDIDATE, OPEN) are source labels and remain scoped to their stated mathematical object.
- The article includes only the genuine dependency closure. Independent families remain inventoried but do not get forced into the Q6–RGS–PSU construction.
- Every included theorem must be restated with hypotheses and a complete derivation in the paper. Repository links are provenance only.
- A finite graph identity, model definition, numerical residual, and physical interpretation are separate evidence classes.

## 2A. Primary repository detailed ledger

See [Q6_THEOREM_COVERAGE_LEDGER.md](Q6_THEOREM_COVERAGE_LEDGER.md) for all 311 primary paths, their register hints, the current 27-path gap and article dispositions. That ledger remains the file-by-file primary index; this cross-repository document adds the companion records and updates the total scope.

## 3. Companion formal suite S01–S51 (51 records)

**Canonical source:** `rgs-qlg-quaternion-bridge/docs/INTEGRATED_MATHEMATICAL_SUITE_FORMALIZATION_2026-11-25.md`  
**Evidence matrix:** `docs/51_STEP_EVIDENCE_MATRIX_2026-11-26.md`  
**Source commit:** `7842c60ff2cf6ce5554fe6d6c528355545293489`

The suite is a 51-record formalization sequence in one canonical document, not 51 independent theorem files. The evidence matrix supplies implementation, exact test path, retained artifact and next obligation. Statuses below are copied from that matrix, not upgraded from passing tests. The article treatment column records the current manuscript boundary.

| ID | Mathematical item | Companion status | Implementation / test evidence | Remaining obligation | Article treatment |
|---|---|---|---|---|---|
| S01 | Hamilton quaternions | PROVED. | src/quaternions.py; test: tests/test_quaternion_algebra.py; artifact: — | Add symbolic/algebraic certificate only if formalized beyond unit tests. | Core; Appendix B.1 proves unit quaternions ≅ SU(2). |
| S02 | Double cover SU(2)→SO(3) | PROVED. | src/su2_lifts.py; src/rotations.py; test: tests/test_su2_so3.py; artifact: — | Proof is standard; test verifies implementation conventions. | Core; Appendix B.2 proves SU(2) → SO(3) double cover. |
| S03 | Binary icosahedral group 2I | group structure PROVED; explicit quaternion list/closure audit NUMERICAL or FINITE-EXACT according to arithmetic used. | src/binary_icosahedral.py; src/representations_2i.py; test: tests/test_binary_icosahedral.py; tests/test_representations_2i.py; artifact: results/json/quaternion_bridge_2i_audit.json | Distinguish exact arithmetic closure from floating-point audit. | Core; Appendix B.3 proves the 2I preimage order; explicit list audit remains separate. |
| S04 | Intertwiners and Schur | PROVED under irreducibility hypotheses. | src/q6_2i_intertwiners.py; src/rgs_icosahedral_q6_intertwiner.py; test: tests/test_q6_2i_intertwiners.py; tests/test_rgs_icosahedral_q6_intertwiner.py; artifact: — | Record irreducibility evidence for each applied representation. | Core; Appendix B.4 proves Schur under irreducibility. |
| S05 | Six-cube graph | PROVED. | src/q6_complex.py; test: tests/test_q6_complex.py; artifact: — | Graph counts follow directly from definition. | Core; Appendix A.1 proves Q6 counts and graph structure. |
| S06 | Graph Laplacian spectrum | PROVED. | src/q6_spectral_audit.py; test: tests/test_q6_spectral_audit.py; artifact: — | Retain Walsh-character derivation; numerical diagonalization is cross-check. | Core; Appendix A.1 proves Walsh spectrum and heat trace. |
| S07 | Oriented square complex | PROVED; implementation FINITE-EXACT. | src/q6_complex.py; test: tests/test_q6_complex.py; artifact: — | Retain integer incidence matrices and B1 B2 = 0 certificate. | Core; Appendix A.2 proves incidence and boundary-of-boundary. |
| S08 | Graph cycle rank versus filled complex homology | PROVED when the integer rank certificate is retained; otherwise FINITE-EXACT audit pending. | src/q6_complex.py; test: tests/test_q6_complex.py; artifact: — | Attach exact integer ranks of B1 and B2; graph rank 129 is not filled-complex beta1. | Core; Appendices A.3–A.4 distinguish graph cycle rank from filled-complex homology. |
| S09 | Weighted combinatorial Hodge Laplacians | PROVED for the declared positive weights; finite matrices FINITE-EXACT. | src/q6_hodge_laplacian.py; src/q6_geometric_hodge.py; test: tests/test_q6_hodge_laplacian.py; tests/test_q6_geometric_hodge.py; artifact: — | Keep arbitrary positive cochain weights distinct from geometric DEC stars. | Core; Appendix A.4 proves finite weighted Hodge decomposition; geometric DEC stars remain a separate model. |
| S10 | Antipodal involution | FINITE-EXACT audit. | src/q6_complex.py; test: tests/test_q6_complex.py; artifact: — | Explicitly retain signed cell permutations and chain-map identities. | Core; Appendix A.5 proves the cellular complement chain involution; physical sheet interpretation excluded. |
| S11 | Recovered RGS seed | REPRODUCIBLE NUMERICAL reconstruction. | src/rgs_q6_induced_metric.py; test: tests/test_rgs_q6_induced_metric.py; artifact: docs/recovered-rgs-psu-artifacts.md | Pin source data hash, state ordering, units and provenance manifest. | Numerical source reconstruction only; not a theorem proof in the paper. Keep provenance/hash and seed geometry as a separate input. |
| S12 | Octahedral symmetry Oh | FINITE-EXACT for group/permutation data; NUMERICAL for floating coordinates. | src/rgs_q6_oh_action.py; src/rgs_icosahedral_q6_intertwiner.py; test: tests/test_rgs_q6_oh_action.py; tests/test_rgs_icosahedral_q6_intertwiner.py; artifact: — | Separate exact signed-permutation action from floating-coordinate residuals. | Finite exact group action plus numerical coordinate audit; not yet reproduced as a self-contained article result. |
| S13 | Edge and face metrics | NUMERICAL. | src/rgs_q6_induced_metric.py; test: tests/test_rgs_q6_induced_metric.py; artifact: — | Report degeneracies, units, precision and tolerance. | Numerical metric audit; no general theorem. Keep as data/implementation evidence. |
| S14 | Rank of the induced pullback metric | PROVED by linear algebra. | src/rgs_q6_induced_metric.py; test: tests/test_rgs_q6_induced_metric.py; artifact: — | Linear-algebra proof rank((DX)^T DX) ≤ 3; do not call it a 6D nondegenerate metric. | Appendix I.1 proves rank((DX)^T DX) ≤ 3 and the resulting degeneracy of any Q6→R³ pullback. |
| S15 | Graph P1 FEM | PROVED for the stated 1D element; assembled matrices FINITE-EXACT or NUMERICAL. | src/q6_barycentric_fem.py; test: tests/test_q6_barycentric_fem.py; artifact: — | Mass matrix requires declared measure/quadrature; not 3D FEM by implication. | One-dimensional P1 element theorem and assembled finite data; not a 3D/4D FEM convergence theorem. Needs explicit measure and assembly hypotheses if used. |
| S16 | Ellis–RGS curved mesh family | FINITE CONSTRUCTION. | src/rgs_ellis_refinement.py; test: tests/test_rgs_ellis_refinement.py; artifact: — | Finite construction does not prove uniform shape regularity. | Finite curved mesh construction only; uniform shape regularity is open. |
| S17 | Flat periodic P1 Mosco theorem | PROVED under the flat benchmark hypotheses. | src/flat_torus_refinement.py; src/mosco_torus.py; test: tests/test_flat_torus_mosco_p1.py; tests/test_flat_torus_refinement.py; tests/test_mosco_torus.py; artifact: docs/FLAT_TORUS_G6_P1_MOSCO_PROOF.md | Keep hypotheses and common-Hilbert-space reconstruction attached to theorem. | Appendix I.2 now reproduces the flat periodic P1 Mosco liminf and recovery proof under common-L², periodic, shape-regular Freudenthal hypotheses; curved RGS transfer remains open. |
| S18 | Curved Ellis–RGS Mosco problem | OPEN. | src/rgs_ellis_refinement.py; test: tests/test_rgs_ellis_refinement.py; artifact: docs/RGS_MOSCO_CURVED_REFINEMENT_PROGRAM.md; docs/RGS_ELLIS_CURVED_G4_COMMON_L2.md | Missing proof: uniform element-map/Jacobian/metric bounds, coercivity, compactness, liminf and recovery. | Open curved Ellis–RGS Mosco problem; explicitly not claimed. |
| S19 | Aperiodic qutrit chain | FINITE MODEL + NUMERICAL diagonalization. | src/qutrit_aperiodic.py; test: tests/test_qutrit_aperiodic.py; artifact: docs/QUTRIT_APERIODIC_ENTANGLEMENT.md | No QCD derivation; record boundary conditions and symmetry sector. | Independent finite qutrit model; exclude from core unless a proved interface to Q6 is established. |
| S20 | Gauge-covariant qutrit–Q6 embedding | FINITE-EXACT/NUMERICAL according to implementation. | src/qutrit_q6_coupling.py; test: tests/test_qutrit_q6_coupling.py; artifact: docs/QUTRIT_Q6_GAUGE_COVARIANT_EMBEDDING.md | Gauge covariance of finite model is not dynamical Yang–Mills. | Finite gauge-covariant qutrit–Q6 embedding; model-specific and not a Yang–Mills derivation. Pending interface decision. |
| S21 | Q3, Omega and Beneš networks | FINITE-EXACT if exhaustive enumeration and wiring are archived. | src/interconnection_networks_8x8.py; src/q3_q6_network_bridge.py; test: tests/test_interconnection_networks_8x8.py; tests/test_q3_q6_network_bridge.py; artifact: results/interconnection_networks_8x8_audit.json | Retain wiring, stage order and exhaustive reachable-permutation list. | Finite network enumeration; separate PRISM/network application unless dependency is proved. |
| S22 | Trigram–hexagram encoding | PROVED as a finite encoding under bijectivity; selected instance FINITE-EXACT. | src/trigram_q3_theorems.py; src/q3_q6_network_bridge.py; test: tests/test_trigram_q3_theorems.py; tests/test_q3_q6_network_bridge.py; artifact: results/q3_q6_network_prism_audit.json | A bijective encoding does not imply identification with PRISM. | Encoding bijection; does not identify PRISM with Q6. Separate application. |
| S23 | Kathara graph transcription | FINITE MODEL; counts/planarity are conditional on the transcription and embedding. | src/kathara_15_line_graph.py; test: tests/test_kathara_15_line_graph.py; artifact: docs/KATHARA_15_LINE_GRAPH_FACE_AUDIT.md | Counts depend on declared source diagram and transcription. | Kathara graph transcription depends on declared source diagram; separate application. |
| S24 | Kathara cellular chain complex | FINITE-EXACT. | src/kathara_cellular_complex.py; test: tests/test_kathara_cellular_complex.py; artifact: docs/KATHARA_CELLULAR_COMPLEX_AUDIT.md | Retain integer boundary matrices, ranks and B1 B2 = 0. | Exact Kathara cellular chain complex; separate unless a chain map into the core construction is used. |
| S25 | Krystal Spiral square similarity | PROVED CONDITIONAL. | src/kathara_square_similarity.py; test: tests/test_kathara_square_similarity.py; artifact: docs/KATHARA_KRYSTAL_SPIRAL_SQUARE_GEOMETRY.md | Similarity follows from stated transform; no tribonacci/physical derivation. | Conditional square similarity; no physical/tribonacci derivation. Separate. |
| S26 | Kathara–Q6 chain-map gates | CANDIDATE/FINITE-EXACT for tested matrix properties; metric canonicity OPEN. | src/kathara_q6_chain_map.py; src/kathara_q6_nondegenerate_chain_map.py; test: tests/test_kathara_q6_chain_map.py; tests/test_kathara_q6_nondegenerate_chain_map.py; artifact: docs/KATHARA_Q6_CHAIN_MAP_GATE_C.md; docs/KATHARA_Q6_NONDEGENERATE_GATE_D.md | Separate chain-map identities from injectivity, cellular embedding and metric canonicity. | Candidate chain-map gates; metric canonicity open. Include only if PRISM/Kathara map becomes a required construction dependency. |
| S27 | Barycentric triangle quadrature | PROVED for the stated moment identities; implementation audit NUMERICAL/FINITE-EXACT. | src/barycentric_triangle_quadrature.py; src/barycentric_geometry.py; test: tests/test_barycentric_triangle_quadrature.py; artifact: docs/GATE_E1_BARYCENTRIC_COVARIANCE_QUADRATURE.md | Not the 6D covariance of Q6. | Barycentric triangle moments; adjacent to Appendix C but not identical to the Q6/4-simplex covariance. Needs its own dimension-specific proof if used. |
| S28 | Dyadic Q6 2-skeleton subdivision | FINITE-EXACT. | src/q6_dyadic_refinement.py; src/rgs_q6_cubical_refinement.py; test: tests/test_q6_dyadic_refinement.py; tests/test_rgs_q6_cubical_refinement.py; artifact: docs/Q6_DYADIC_SUBDIVISION_CHAIN_MAP.md | Retain chain-map matrices and integer counts at each level. | Core discrete-refinement identity; Appendix F.1 contains the dyadic subdivision chain-map proof. |
| S29 | Five-factor directional embedding obstruction | PROVED under that definition. | src/q6_prism_embedding_obstruction.py; test: tests/test_q6_prism_embedding_obstruction.py; artifact: docs/research/Q6_PRISM_EMBEDDING_OBSTRUCTION.md; results/q6_prism_embedding_audit.json | Not a no-go for arbitrary graph maps or path-valued maps. | Restricted five-factor directional embedding obstruction; separate PRISM result unless that exact map is invoked. |
| S30 | Cubical folding Q6→Q5 | FINITE-EXACT. | src/q6_prism_chain_map.py; test: tests/test_q6_prism_chain_map.py; artifact: docs/research/Q6_PRISM_CUBICAL_CHAIN_MAP.md; results/q6_prism_chain_map_audit.json | Check ∂F=F∂ on complete oriented source-cell list. | Finite-exact cubical folding Q6 → Q5; pending a complete source-formula comparison before article inclusion. |
| S31 | Periodic winding obstruction | PROVED under edge-to-edge and face-compatibility hypotheses. | src/q6_prism_periodic_obstruction.py; test: tests/test_q6_prism_periodic_obstruction.py; artifact: docs/research/Q6_PRISM_PERIODIC_WINDING_OBSTRUCTION.md; results/q6_prism_periodic_obstruction_audit.json | Does not apply to path-valued maps. | Periodic winding obstruction under edge-to-edge and face-compatibility hypotheses; separate conditional bridge. |
| S32 | Path-valued homology map | PROVED as an existence construction depending on the chosen basis and path freedom. | src/q6_prism_path_valued_homology.py; test: tests/test_q6_prism_path_valued_homology.py; artifact: docs/research/Q6_PRISM_PATH_VALUED_HOMOLOGY.md; results/q6_prism_path_valued_homology_audit.json | Does not automatically extend over the 240 filled faces. | Path-valued homology map existence under path freedom; does not extend automatically over filled faces. |
| S33 | A6 equivariance obstruction | PROVED CONDITIONAL; retain the exact representations and target action. | src/q6_prism_symmetry_obstruction.py; test: tests/test_q6_prism_symmetry_obstruction.py; artifact: docs/research/Q6_PRISM_SYMMETRY_OBSTRUCTION.md; results/q6_prism_symmetry_obstruction_audit.json | Keep exact source/target module actions; not a no-go for another target. | Conditional A6 equivariance obstruction; separate target-specific result. |
| S34 | Exterior-square target | FINITE-EXACT/PROVED when formula, integrality and equivariance are documented. | src/q6_prism_exterior_square_map.py; test: tests/test_q6_prism_exterior_square_map.py; artifact: docs/research/Q6_PRISM_EXTERIOR_SQUARE_EQUIVARIANT_MAP.md; results/q6_prism_exterior_square_audit.json | Retain integral formula, S6-equivariance and rank-114 kernel certificate. | Finite-exact exterior-square target map; include only if used by the PRISM dependency closure. |
| S35 | GEC-6 root-Cayley model on A5 | PROVED algebraically; finite quotient FINITE-EXACT. | src/gec6_a5_root_cayley_torus.py; test: tests/test_gec6_a5_root_cayley_torus.py; artifact: docs/research/GEC6_A5_ROOT_CAYLEY_PERIODIC_MODEL.md; results/gec6_a5_root_cayley_audit.json | A5 denotes root lattice {x∈Z⁶:Σxᵢ=0}, not alternating group. | GEC-6 A5 root-Cayley model; algebraic result with finite quotient. Separate spectral sector pending explicit map to Q6. |
| S36 | GEC-6 spectrum for m=3 | PROVED if Fourier character classification is complete; cross-check NUMERICAL. | src/gec6_a5_spectral.py; test: tests/test_gec6_a5_spectral.py; artifact: docs/research/GEC6_A5_LAPLACIAN_SPECTRUM_M3.md; results/gec6_a5_laplacian_spectrum_m3.json | Retain full character-classification argument; diagonalization is corroboration. | GEC-6 m=3 spectrum; Fourier classification must be reproduced before article use; numerical diagonalization is only corroboration. |
| S37 | General-modulus spectral gap | PROVED only with a global minimum certificate and uniform remainder estimate; otherwise OPEN/NUMERICAL. | src/gec6_a5_spectral.py; test: tests/test_gec6_a5_spectral.py; artifact: results/gec6_a5_gap_scaling_m3_m10.json | Finite m data cannot prove asymptotic limit; needs global minimum certificate and uniform remainder. | General-modulus spectral gap is open; do not promote finite m data to an asymptotic theorem. |
| S38 | Flat A5 torus spectrum | PROVED only under the declared metric/scale normalization; otherwise CONDITIONAL. | src/gec6_a5_continuum_torus.py; test: tests/test_gec6_a5_continuum_torus.py; artifact: docs/research/GEC6_A5_CONTINUUM_TORUS_SPECTRUM_AND_DEAQUINO_BRIDGE.md; results/gec6_a5_continuum_spectrum.json | State lattice metric and dual-lattice normalization explicitly. | Flat A5 torus spectrum conditional on metric/scale; separate from the Q6 link-torus quotient. |
| S39 | Algebraic De Aquino threshold | Threshold PROVED; A5 bridge CANDIDATE/OPEN | src/rgs_d5_scale_identifiability.py; test: tests/test_rgs_d5_scale_identifiability.py; artifact: docs/research/DEAQUINO_PENTAGON_A5_MOMENTUM_NORMALIZATION.md | Derive factor 1/4, physical momentum map and dynamical intertwiner; algebraic zero alone does not. | Algebraic De Aquino threshold proved, but A5 physical bridge candidate/open; not a physical law. |
| S40 | Pentagon frame normalization | PROVED CONDITIONAL. | src/rgs_d5_scale_identifiability.py; test: tests/test_rgs_d5_scale_identifiability.py; artifact: docs/research/DEAQUINO_PENTAGON_A5_MOMENTUM_NORMALIZATION.md | Balanced five-amplitude ansatz is not shown to be dynamically selected. | Pentagon-frame normalization conditional; balanced ansatz not dynamically selected. |
| S41 | Shear derivative of implemented Q6 action | PROVED for the declared action derivative; finite-difference audit NUMERICAL. | src/q6_action_stress.py; src/unified_discrete_action.py; test: tests/test_q6_action_stress.py; tests/test_unified_discrete_action.py; artifact: docs/Q6_ACTION_DERIVED_SHEAR_RESPONSE.md | Do not identify automatically with full physical stress tensor. | Derivative of the declared finite Q6 action; finite-difference corroboration. Do not identify with a full physical stress tensor. |
| S42 | Inverse-square link-weight shear | PROVED CONDITIONAL | src/q6_metric_wilson_response.py; test: tests/test_q6_metric_wilson_response.py; artifact: docs/Q6_METRIC_WILSON_RESPONSE.md | Separate link-weight response from Wilson plaquette derivative. | Inverse-square link-weight shear conditional on the declared metric response. |
| S43 | Metric-weighted plaquette response | CONDITIONAL + NUMERICAL. | src/q6_metric_wilson_response.py; test: tests/test_q6_metric_wilson_response.py; artifact: — | Need compatible dual measures for a full DEC Hodge star. | Metric-weighted plaquette response conditional/numerical; compatible dual measures still needed for a full DEC Hodge star. |
| S44 | Two-sheet covariant matter energy | PROVED for the discrete form; model choice CONDITIONAL; derivative audit NUMERICAL. | src/psu_two_sheet_dirac.py; test: tests/test_psu_two_sheet_dirac.py; artifact: docs/PSU_TWO_SHEET_DIRAC_SPECTRAL_BRIDGE.md | Not a Dirac action absent spinor, Clifford, measure and limit structures. | Two-sheet discrete matter energy has an exact algebraic part but model choice is conditional; Appendix H.5 proves only the sheet/chirality lock projector, not the full operator/domain theorem. |
| S45 | Gibbs stress benchmark | Detailed balance PROVED; correlations NUMERICAL | src/q6_gibbs_dynamics.py; test: tests/test_q6_gibbs_dynamics.py; artifact: docs/Q6_GIBBS_STRESS_CORRELATIONS.md | Monte Carlo step is algorithmic time, not physical time. | Gibbs detailed balance proved for the algorithm; correlations are numerical and Monte Carlo time is not physical time. |
| S46 | Finite OU Green–Kubo integral | PROVED under stated stability assumptions; implementation FINITE-EXACT/NUMERICAL. | src/q6_hypercube_gk_supergolden.py; src/thermodynamics.py; test: tests/test_q6_hypercube_gk_supergolden.py; tests/test_thermodynamics.py; artifact: docs/Q6_HYPERCUBE_GREEN_KUBO_SUPERGOLDEN.md | Physical viscosity needs calibrated time, stress, FDT, equilibrium and limits. | Appendix I.3 proves the finite spectral-projector integral and zero-mode criterion; stationarity additionally requires the OU Lyapunov equation, and physical viscosity remains open. |
| S47 | Scalar spectrum on S³/2I | PROVED with the dossier's action conventions; finite multiplicities FINITE-EXACT. | src/binary_icosahedral.py; src/representations_2i.py; test: tests/test_binary_icosahedral.py; tests/test_representations_2i.py; artifact: docs/PELLIS_A_2I_SPECTRAL_GEOMETRY.md; results/json/quaternion_bridge_2i_audit.json | Retain action conventions and exact Reynolds/Molien multiplicities. | Scalar spectrum on S³/2I is a separate spectral theorem; Appendix B.3 proves group order only, not the spectral multiplicities. |
| S48 | Two-sheet self-adjoint operators | SU(2) intertwiner PROVED; edge exchange CONDITIONAL on sheet-compatible weights; operator self-adjointness must be checked per domain/operator. | src/pellis_su2_fibre.py; src/psu_two_sheet_dirac.py; test: tests/test_pellis_su2_fibre.py; tests/test_psu_two_sheet_dirac.py; artifact: docs/PELLIS_B_TWO_SHEET_SELF_ADJOINT_OPERATORS.md | Specify dense domain, adjoint blocks, invariant domain and weight symmetry. | Two-sheet self-adjoint operator result is domain-specific/conditional; Appendix H.5 does not replace the operator-domain proof. |
| S49 | D6 channel intertwiner | factorization/commutant FINITE-EXACT; dipole ℓ=1 identification CANDIDATE; physical GSR selection OPEN. | src/pellis_d6_commutant.py; src/fibonacci_d6_channel_intertwiner.py; test: tests/test_pellis_d6_commutant.py; tests/test_fibonacci_d6_channel_intertwiner.py; artifact: docs/PELLIS_C_D6_CHANNEL_INTERTWINER.md | D6 allows independent 1 and 2 blocks; does not force triplet degeneracy. | D6 commutant is finite-exact; dipole ℓ=1 and physical selection remain candidate/open. |
| S50 | RGS–PSU–PRISM–Pellis bridge discipline | separation is a formal methodological constraint; physical maps remain OPEN. | src/rgs_physics_architecture.py; test: tests/test_rgs_physics_architecture.py; artifact: docs/PELLIS_D_RGS_PSU_PRISM_INTEGRATION.md | For every bridge give Hs,Ht,T and preserved property; dimensions/spectra are not maps. | Bridge discipline is an architectural constraint, not a physical map theorem; physical maps remain open. |
| S51 | D6 splitting and possible triplet degeneracy | first statement PROVED; SO(3)-based degeneracy CONDITIONAL; its applicability to Pellis/GSR OPEN. | src/pellis_d6_operator_gate.py; src/pellis_d6_commutant.py; test: tests/test_pellis_d6_operator_gate.py; tests/test_pellis_d6_commutant.py; artifact: docs/PELLIS_C_D6_CHANNEL_INTERTWINER.md | Triplet degeneracy needs a larger irreducible symmetry plus invariant operator/domain. | D6 splitting is finite-exact; triplet degeneracy is conditional on a larger irreducible symmetry and invariant operator/domain. |

## 4. Companion 14-entry master catalogue (summary layer)

**Canonical source:** `rgs-qlg-quaternion-bridge/docs/MASTER_CATALOGUE_LAWS_THEOREMS.md` and `docs/MASTER_CATALOGUE_PHASE6_10_ADDENDUM.md`.  
**Machine-readable source:** `results/catalogue/laws_theorems_registry.json`.  
**Source commit:** `7842c60ff2cf6ce5554fe6d6c528355545293489`.

These 14 entries are a curated summary catalogue, not 14 additional independent theorem records. Several summarize the same mathematical objects already represented by S01–S51 and/or primary theorem cards. They are retained as a distinct namespace; no double counting or automatic proof promotion is allowed.

| Catalogue ID | Title | Status labels | Scope | Source files |
|---|---|---|---|---|
| Q6-CX-001 | Q6 cellular complex and incidence | EXACT_FINITE, PROVEN | canonical 6-cube 2-skeleton | src/q6_complex.py; tests/test_q6_complex.py |
| Q6-SP-002 | Hypercube Laplacian spectrum | PROVEN | canonical graph Q6 | src/q6_complex.py |
| RGS-GEO-003 | Curved Clifford field from coframe | PROVEN, NUMERIC | each site with invertible coframe and consistent signature | docs/WEILER_PHASE6_THEOREM_MAP.md; results/json/rgs_q6_phase6_reference_audit.json |
| RGS-SPIN-004 | Polar SO(3)-to-SU(2) edge lift | CANDIDATE, NUMERIC | archived finite RGS-Q6 data | results/json/rgs_q6_phase6_reference_audit.json |
| RGS-DIRAC-005 | Spatial discrete Dirac operator | MODEL, NUMERIC | 256-dimensional archived finite operator | results/json/rgs_q6_phase6_reference_audit.json |
| RGS-WILSON-006 | Covariant Wilson graph Laplacian | PROVEN, NUMERIC | unitary links and nonnegative edge weights | docs/CHIRAL_WILSON_AUDIT.md; results/json/rgs_q6_wilson_audit.json |
| RGS-WILSON-007 | Euclidean Wilson convention correction | EXACT_FINITE, PROVEN | specified periodic symbol and operator convention | docs/WEILER_PHASE6_THEOREM_MAP.md; docs/WILSON_REFINEMENT_OVERLAP_DIRAC_KAHLER.md |
| WILSON-SCALE-008 | Wilson scaling window | PROVEN | regular periodic Fourier lattice symbol | src/wilson_refinement.py; examples/wilson_refinement_audit.py; docs/WILSON_REFINEMENT_OVERLAP_DIRAC_KAHLER.md |
| MOSCO-TORUS-009 | Flat periodic-torus Mosco prototype | PROVEN | flat periodic torus and explicitly stated common-Hilbert/Fourier assumptions | docs/MOSCO_PROTOTYPE_REGULAR_TORUS.md; src/mosco_torus.py; tests/test_mosco_torus.py |
| DK-Q6-010 | Combinatorial Dirac-Kahler operator | PROVEN, EXACT_FINITE | unweighted Q6 2-skeleton cochains | src/dirac_kahler.py; docs/WILSON_REFINEMENT_OVERLAP_DIRAC_KAHLER.md |
| OVERLAP-GW-011 | Finite overlap Ginsparg-Wilson identity | PROVEN, NUMERIC | finite gamma5-Hermitian kernel with nonzero Hermitian-kernel gap | src/overlap_dirac.py; results/json/rgs_q6_phase10_index_spectral_flow.json |
| OVERLAP-LOC-012 | Finite overlap locality diagnostics | NUMERIC, OPEN | one archived Q6 matrix and sampled rho values | results/json/rgs_q6_phase10_index_spectral_flow.json |
| THERM-MOB-013 | Finite Mobius spectral thermodynamics | NUMERIC, MODEL | specified finite 24-level-per-sector spectrum | docs/MOBIUS_HAWKING_THERMODYNAMICS.md; src/thermodynamics.py |
| WEILER-EQV-014 | Geometric equivariance constraints | PROVEN, OPEN | standard equivariant-map theorems plus partial Q6 implementation | docs/WEILER_PHASE6_THEOREM_MAP.md |

## 5. Original primary register gap: 27 live records (now added on rebuild branch)

The original main snapshot had 311 Markdown theorem files and only 284 unique paths in the generated register. The exact 27-path gap is listed below for audit provenance. All 27 now have generated rows on `fix/regenerate-theorem-register-2026-12-05`; main will reflect this only after the rebuild PR is merged.

- `theorems/Q6-hexagram-cubical-betti-bridge.md`
- `theorems/T016-nielsen-ninomiya.md`
- `theorems/T113J-icosahedral-phonon-phason-green-operator.md`
- `theorems/T146-q6-ivm-psu-spinorial-lift.md`
- `theorems/T147-spinorial-rgs-q6-spin6-dirac-antitwin.md`
- `theorems/T148-psu-antitwin-chiral-fluid-gauge.md`
- `theorems/T149-q6-clifford-graph-dirac-spectrum.md`
- `theorems/T156-h4-600cell-molien-green-comparison.md`
- `theorems/T157-2i-cayley-600cell-exact-spectrum.md`
- `theorems/T158-c6-subgroups-and-restrictions.md`
- `theorems/T158-exact-molien-green-spectral-transform.md`
- `theorems/T159-full-molien-periodic-green.md`
- `theorems/T160-covariant-gradient-galerkin.md`
- `theorems/T160-covariant-whitney-commuting-defect.md`
- `theorems/T160-vesica-frame-naturality.md`
- `theorems/T161-q6-ivm-rhombic-triacontahedron-lorentzian-spin-lift.md`
- `theorems/T162-q6-barycentric-gradient-lorentzian-lift.md`
- `theorems/T162-refined-covariant-whitney-commuting-defect.md`
- `theorems/T163-q6-golden-cut-project-lorentzian-4complex.md`
- `theorems/T164-quaternionic-three-branch-spin-resolution.md`
- `theorems/T165-biquaternionic-lorentzian-spin-lift.md`
- `theorems/T166-q6-vertex-link-pl-obstruction.md`
- `theorems/T167-q6-square-complex-4d-handlebody-thickening.md`
- `theorems/T168-q6-deterministic-square-attaching-words.md`
- `theorems/T169-q6-lorentzian-sl2c-cartan-links.md`
- `theorems/T170-q6-4skeleton-homological-manifold-obstruction.md`
- `theorems/number_theory/gauss_phase_cyclotomic_intersection_q5_q7_q13.md`

## 6. Required synchronization actions

1. **Completed on rebuild branch:** regenerate the primary `THEOREM_MASTER_REGISTER.md/.csv` from all 311 live source paths. Verified one CSV header, 311 unique paths in each output, and exact path parity. The main branch awaits PR merge.
2. Regenerate the companion `UNIFIED_THEOREM_EDGES.json` and graph documentation from the same primary tree; update the 284→311 primary count and remove stale statements that T146–T149/T161 are only branch proposals where they now exist on main.
3. Re-resolve the 306 dependency declarations against full path-stable IDs. The 101 ambiguous display-ID references and 3 unresolved references must remain unresolved until card-level review; never turn filename/topic arrows into proof edges.
4. Review all 51 suite records against their evidence matrix and decide, one by one, whether each belongs to the article's dependency closure, is a separate application, or remains conditional/open.
5. Keep the 14 catalogue entries as a summary layer and explicitly map overlap to suite/primary records before using them as independent evidence.
6. Reconcile all 27 primary missing cards and the 27-chapter monograph crosswalk.
7. For every included record, extract its complete proof, hypotheses and limits. Numerical/implementation evidence must retain exact test/artifact provenance and must not be presented as a theorem proof.

## 7. Immediate article-closure priorities from the companion suite

- **Proof transcription still needed:** S15 (P1 element/assembly assumptions), S27 (triangle barycentric moments if used), S30–S34 (PRISM chain-map family only if required), S36 (GEC-6 Fourier classification if required), S47 (S³/2I scalar spectral multiplicities if required).
- **Conditional/open boundaries:** S16, S18, S26, S29, S31–S33, S37–S40, S42–S45, S48–S51.
- **Independent model/application candidates:** S19–S25 and parts of S35–S40; include only with a proved map into the central construction.
- **Already transcribed into article:** S01–S10, S14, S17, S28 and S46, within the precise scopes stated in Appendices A–B, F.1 and I.1–I.3.

## 8. Release gate

The paper is not complete until:
- primary register and companion graph are refreshed to the current source snapshots;
- all primary 311 records have a final disposition;
- all 51 companion suite records have an explicit inclusion/exclusion/conditional disposition;
- the 14 catalogue entries have overlap mapping and no double-counting;
- the 27-chapter crosswalk is updated;
- every theorem in the dependency closure is fully proved in the manuscript;
- all open physical and continuum bridges remain explicitly labelled as open.

No formal proof-assistant verification or full CI run is claimed by this ledger.


### Register artifact integrity finding

A structural inspection of the original main outputs found that the 284-path register was not a clean single-generation artifact:

- `THEOREM_MASTER_REGISTER.md` contains **564 table rows but only 284 unique file paths**: the 284-card table has been concatenated twice.
- `THEOREM_MASTER_REGISTER.csv` contains **two concatenated schema blocks**: the first header has 18 columns and 280 rows; the second header has 19 columns and 284 rows. Across both blocks there are 564 data rows, 284 unique theorem paths, and 280 duplicated paths.
- The four primary cards present in the Markdown table but absent from the CSV's first schema block are T157/T158/T159/T160 vertex-fixed / snub-cube records; the second schema block contains them.
- The generator script writes one 19-column schema using overwrite mode. The rebuild branch has now regenerated both files from the complete 311-file source tree; no generated file was hand-edited.

Therefore “284 registered paths” describes the original main snapshot only, not the rebuild branch. The rebuild branch replaces both files cleanly and has verified one CSV header, 311 rows, 311 unique paths, and exact Markdown/CSV parity.


**Companion documentation PR:** [rgs-qlg-quaternion-bridge #248](https://github.com/fabianleonaressi95/rgs-qlg-quaternion-bridge/pull/248) marks graph v5 historical and adds the current inventory to its machine-readable registry without changing the historical v5 node/edge totals.
