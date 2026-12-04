# Live theorem inventory and article proof-coverage ledger

**Snapshot:** 4 December 2026  
**Branch:** `paper/q6-discrete-laws-synthesis-2026-12-04`  
**Purpose:** reconcile the live primary theorem tree with the generated register and track article coverage without treating heuristic labels as author-certified.

## 1. Inventory reconciliation

- Live `theorems/` tree: **311 Markdown files** (root plus `number_theory/` and `spectral/`).
- Generated `docs/THEOREM_MASTER_REGISTER.md`: **284 unique registered file paths**.
- Live files absent from the register: **27**.
- Older 24-November crosswalk snapshot: 239 records.
- 27-November dependency graph snapshot: 280 records.

The 27 missing paths below are not silently discarded. The master register must be regenerated or otherwise reconciled, and the 27-chapter proof map must be refreshed against the live tree. The register's status column is heuristic; it is reproduced here only as an index hint, not as an epistemic certification.

## 2. Live file-by-file ledger

| Source card | Register status (heuristic) | Article treatment / disposition |
|---|---|---|
| `theorems/001-fixed-lattice-temporal-wilson-limit.md` | heuristic: PROVED | G.7 — proved fixed-spatial-lattice temporal strong limit |
| `theorems/B1-B3-bernoulli-rgs-hodge.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_ACTUAL_JUMP_MEASURE_DECOMPOSITION_OPEN_2026-11-23.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_DETERMINING_SEQUENCE_M0_2026-11-21.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_EXTENSIONS_STUDY_2026-11-21.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_EXTENSIONS_VARIABLE_M_ANISOTROPIC_2026-11-21.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_EXTENSIONS_VARIABLE_M_ANISOTROPIC_AUDIT_2026-11-21.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_FINITE_JUMP_GRAPH_GEOMETRY_2026-11-22.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_GENERAL_ISOTROPIC_RECOVERY_2026-11-21.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_GEOMETRY_A_TERMINAL_TRACE_AND_STRIP_SEPARATION_2026-11-23.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_GTILDE_OPTIMIZATION_NUMERICAL_2026-11-21.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_LOCALIZATION_LEMMA_2026-11-21.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_MINIMALITY_CONVEX_BULK_NORM_JUMP_2026-11-21.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_NONZERO_BULK_DISARRANGEMENT_2026-11-21.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_NUCLEAR_NORM_CELL_AND_BULK_OPTIMIZATION_2026-11-21.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_NUCLEAR_NORM_CELL_PROBLEM_2026-11-21.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_PARTITION_RECOVERY_AND_CELL_FORMULA_2026-11-21.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_POLYHEDRAL_AFFINE_THEOREM_2026-11-21.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_POLYHEDRAL_CFI_TRANSFER_AUDIT_2026-11-23.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_POLYHEDRAL_GENERAL_RECOVERY_2026-11-21.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_QUADRATIC_JUMP_GENERAL_2026-11-21.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_QUADRATIC_JUMP_RELAXATION_2026-11-21.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_QUADRATIC_RECOVERY_DIAGONAL_2026-11-23.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_SBV_DENSITY_ATTEMPT_2026-11-21.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_SBV_ISOTROPIC_THEOREM_2026-11-21.md` | heuristic: CANDIDATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_SKELETON_INTERIOR_LAMINATE_ESTIMATE_2026-11-23.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_SPLITTING_LEMMA_FRAMEWORK_2026-11-21.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_VARIABLE_GRADIENT_RECOVERY_PROOF_2026-11-21.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_CF_VARIABLE_M_ANALYTICAL_RECOVERY_2026-11-21.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/C60_SURFACE_STRUCTURED_DEFORMATION_2026-11-21.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/CYM-T001-courant-nodal-domain-bound.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/EQC-1-ternary-hexagram-qutrit-register.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/EQC-2-instruction-algebra-compiler.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/EQC-3-hexagram-geometry-gates.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/EQC-3-rgs-native-symmetry-gates.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/EQC-4-hamming-automorphism-clifford.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/EQC-MQM1-anisotropic-stabilizer.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/EQC-RGS-Q6-gate-realization.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/EQC-RGS-Q6-minimal-gates.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/FACTOR_HALF_ORIGINS_LIOUVILLE_LITERATURE_2026-11-24.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/KRYSTALLO_SUPERGOLDEN_FINE_STRUCTURE_BRIDGE_AUDIT_2026-11-23.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/M1-q6-holder-gauge-strong-resolvent.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/M2-minkowski-q6-one-axis-reflection.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/M3-minkowski-q6-d4-cell-orbit-closure.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/MQ-T002-four-valent-spin-half-intertwiner-dimension.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/MQ-T003-invariant-one-link-gluing.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/MQ-T005-rgs-tetrahedron-classical-flux-closure.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/MQM-Q6-symmetry-stabilizer.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/MQM-multidimensional-structure.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/MQM1-discriminant-analysis.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/MQM1-local-determinant-coupling.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/MQM1-local-psu-scalar-field.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/MQM1-q6-quantum-geometry-backreaction.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/MQM1-rgs-metric-reference.md` | heuristic: CANDIDATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/MQM2-dynamical-rgs-q6-symmetry.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/Q6-hexagram-cubical-betti-bridge.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/Q6_FACE_COCHAINS_HODGE_GREEN_KUBO_2026-11-23.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/Q6_GREEN_KUBO_KRYSTALLO_SCALE_BRIDGE_2026-11-23.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/RGS_HALF_SCALE_CARRIER_PROPOSITION_2026-11-24.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S001-silver-ratio-square-corner-tangency.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S002-square-pentagon-supergolden-synthesis.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S003-dirichlet-log-partition-gradient-cumulants.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S004-rgs-seed-fourth-moment-anisotropy.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S005-fourth-jump-moment-graph-laplacian-consistency.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S006-fourth-moment-so3-connection-current.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S007-fourth-moment-maxwell-and-a4-bridge.md` | heuristic: CONDITIONAL | D.1 — exact Maxwell RFF no-go; constitutive response remains candidate |
| `theorems/S008-fourth-moment-coframe-variation.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S009-three-phase-ferraris-coframe-tetrad-bridge.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S009-weber-dedekind-eta-supergolden-class-invariant.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S010-dirichlet-eta-lambert-series-quadratic-zeta.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S010-kathara-quaternionic-rgs-triplet-response.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S011-fdt-density-cone-riemann-cartan-kathara-maxwell.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S011-ikeda-binary-tetrahedral-spectrum.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S012-ikeda-cyclic-binary-polyhedral-spectra.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/S013-general-spherical-space-form-molien-diagonal-actions.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T-BIANCHI.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T-DEC-SE3.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T-DEWIT.md` | heuristic: CANDIDATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T-H2-DISLOC.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T001-liouville-theorem.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T002-d5-bergman-volume-density.md` | heuristic: CONDITIONAL | G.4 — proved geometric determinant; Wilson push-forward open |
| `theorems/T003-wilson-atomic-marginal-no-go.md` | heuristic: CONDITIONAL | G.5 — proved finite-scale atomic no-go |
| `theorems/T004-riemann-sums-bergman-weak-limit.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T005-q6-wilson-fiber-marginal-support.md` | heuristic: CONDITIONAL | G.1 — proved positive fibre sum and Fourier–Haar identity |
| `theorems/T006-q6-wilson-five-torus-quotient.md` | heuristic: PROVED | G.2 — proved gauge quotient to effective 5-torus |
| `theorems/T007-q6-gauge-average-fourier-marginal.md` | heuristic: PROVED | G.3 — proved gauge-averaged Fourier series |
| `theorems/T008-wilson-to-bergman-weak-convergence-criterion.md` | heuristic: CONDITIONAL | G.5 — proved sufficient criterion; Q6 application open |
| `theorems/T009-effective-wilson-fiber-quadratic-form.md` | heuristic: CONDITIONAL | G.6 — conditional rank identity and Gaussian approximation boundary |
| `theorems/T010-para-kahler-liouville-psu.md` | heuristic: CONDITIONAL | C.5 — proved under para-Kähler hypotheses; PSU realization conditional |
| `theorems/T010-rumin-spectrum-poincare-sphere.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T011-para-kahler-liouville-psu.md` | heuristic: CONDITIONAL | C.5 — duplicate formulation of T010; not independent evidence |
| `theorems/T012-su3-baryon-octet-decuplet.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T013-q6-gauge-invariant-baryon-operators.md` | heuristic: CANDIDATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T014-q6-graph-dirac-gauge-covariance.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T015-q6-clifford-free-spectrum.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T016-nielsen-ninomiya-q6-audit.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T016-nielsen-ninomiya.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T017-q6-dirac-refinement.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T019-q6-free-strong-resolvent.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T020-gauge-covariant-q6-strong-resolvent.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T021-critical-sobolev-gauge-trace-audit.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T021-rumin-analytic-torsion-2I.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T022-eventual-hurwitz-rumin-2I.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T023-gamma-reflection-rumin-2I.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T024-reynolds-intertwiners-rumin-2I.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T024-rumin-kitaoka-operator-matching-3d.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T025-rumin-middle-degree-blocks.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T026-mckay-e8-2i-multiplicities.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T027-mckay-molien-rumin-bridge.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T028-nine-twist-torsion-closure.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T029-rumin-gram-matrices-2i.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T030-rumin-explicit-central-differential.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T030-rumin-polar-factorization.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T031-rumin-2i-equivariance.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T032-2i-irrep-molien-projectors.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T032-rumin-fixed-harmonic-matrix.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T033-2i-exact-matrix-units.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T033-equivariant-rumin-torsion-synthesis.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T034-exact-2i-character-table.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T034-explicit-2i-representations.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T035-exact-binary-icosahedral-model.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T036-explicit-2i-irreducible-models.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T037-harmonic-multiplicity-spaces.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T038-rumin-reduced-differential.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T039-rumin-boundary-2i-sectors.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T040-boundary-barnes-zeta.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T041-boundary-barnes-determinant.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T042-full-rumin-torsion-audit.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T043-twisted-2i-rumin-torsion.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T044-exact-twisted-gamma-reduction.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T045-exact-2i-representation-certificate.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T045-individual-rumin-zeta-poles.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T046-hadamard-finite-part-determinants.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T047-ec-weyssenhoff-spin-scaling.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T048-rgs-prism-mosco-changing-spaces.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T049-ellis-rgs-radial-icosphere-discretization.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T049-microscopic-spin-correlation-invariant.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T049A-q6-prism-spin-correlator.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T049B-rgs-ec-q6-prism-axial-current.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T049C-qlg-dirac-intertwiner-classification.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T049D-lorentz-chiral-qlg-embedding.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T050-geometric-spin-chain-bounds.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T051-crank-nicolson-unitarity.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T052-scalar-torsion-variation.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T053-exterior-square-projector-lemma.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T054-static-radial-klein-gordon.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T055-q6-dyadic-subdivision-chain-map.md` | heuristic: PROVED | F.1 — exact integer subdivision chain-map proof |
| `theorems/T056-phase21-trigram-supergolden-permutation-conjugacy.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T057-kathara-square-similarity-center-overlay.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T058-kathara-15-line-planar-face-audit.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T059-kathara-cellular-chain-hodge-audit.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T060-kathara-q3-chain-map.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T061-kathara-q3-chain-homotopy.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T062-kathara-q6-integral-chain-map.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T063-quaternion-su2-so3-double-cover.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T064-finite-su2-lattice-holonomy-gauge-covariance.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T065-cubical-subdivision-chain-map-and-naturality.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T066-herasymov-parity-affine-shared-face-conformity.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T067-stokes-commuting-cubical-face-integral-interpolation.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T068-barycentric-covariance-quadrature-law.md` | heuristic: CONDITIONAL | C.3 — local covariance and Taylor remainder proof |
| `theorems/T069-q6-antipodal-walsh-covariance.md` | heuristic: NUMERICALLY_VERIFIED | C.8 — total covariance and Walsh bit-flip proof |
| `theorems/T070-dirichlet-barycentric-phase-moments.md` | heuristic: CONDITIONAL | C.3 — weighted Dirichlet moments and quadrature proof |
| `theorems/T070-oriented-circumcentric-dual-spherical-icosphere.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T071-angular-dec-consistency-proof-obligations.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T071-conditional-angular-dec-consistency-ellis-icosphere.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T071-q6-cubical-topological-synchronization-audit.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T072-q6-mobius-phase-flat-connection.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T073-unified-football-shell-rgs-prism-limit-program.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T074-icosahedral-shell-binary-lift-hopf-seifert-bridge.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T075-seam-aware-ellipsoidal-ovaloid-reduction.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T076-constitutive-mechanics-fatigue-hysteresis-football-seams.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T077-bernoulli-gradient-barycentre-gauge-fluid-bridge.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T078-phase-theta-zeta-barycentric-spectral-bridge.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T079-morandotti-surface-gradient-barycentre-bridge.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T080-exact-discrete-stokes-qball-structured-gradient.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T081-morandotti-gamma-euler-barycentric-energy.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T082-morandotti-second-order-first-variation-dirichlet-anisotropy.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T083-supergolden-digamma-zeta-gamma-identity.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T084-supergolden-digamma-odd-zeta-accelerated-formula.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T085-supergolden-weber-hurwitz-digamma-bridge.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T086-discrete-structured-deformation-hodge-seam-energy.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T087-covariant-discrete-hodge-curvature-seams.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T088-qball-panel-frames-holonomy-anisotropy.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T089-gauge-fluid-bernoulli-variational-coupling.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T090-whitney-gauge-fluid-discretization.md` | heuristic: NUMERICALLY_VERIFIED | F.2 — exact gauge invariance and quadratic phase/connection derivatives |
| `theorems/T091-frank-burgers-tensorial-anisotropy-composition-law.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T092-local-two-circle-frank-burgers-holonomy-bridge.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T093-conforming-global-assembly-cartan-holonomy.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T094-se2-holonomy-morandotti-audit.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T096-airy-strain-holonomy-nonidentifiability.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T097-barycentric-kinematic-frank-burgers-law.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T098-two-circle-positive-gradient-negative-barycentre-duality.md` | heuristic: PROVED | C.2 — two-circle reflected barycentre and mean-gradient proof |
| `theorems/T099-bicircular-annular-deformation-reconstruction.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T099-nonaffine-vesica-parameter-koopman-bridge.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T099-shao-yong-q6-kirchhoff-network.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T100-hypercube-moire-green-kubo-defects.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T101-trigram-angular-phases-q6-plaquette-holonomy.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T102-cubical-supersymmetry-heat-kernel-sakharov.md` | heuristic: NUMERICALLY_VERIFIED | D.2–D.3 — exact finite supertrace; continuum Sakharov bridge open |
| `theorems/T103-q6-z2-magnetic-holonomy.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T104-q6-cycle-cocycle-holonomy-law.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T105-hexagram-charge-moire-circuit-law.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T106-born-measure-q6-fdt-frank-burgers.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T107-q6-gray-torus-gibbs-fdt-defect-test.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T108-boolean-influences-q6-laplacian-cohomology.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T109-qn-dimension-uniform-influence-gap.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T110-xy-torus-vortex-kthny-bkt.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T111-gp-zero-vortex-refinement.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T112-golden-ratio-kthny-defect-geometry.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T113-quasicrystal-phonon-phason-gravitational-mass.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T113A-metric-action-phonon-phason-mode-sensitivity.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T113B-ekn-acoustic-gravitational-mass-control.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T113C-icosahedral-phonon-phason-elasticity.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T113D-q6-rgs-phonon-internal-mode.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T113E-q6-rgs-t2u-triplet-stability.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T113F-q6-graph-elastic-stabilization.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T113G-cut-project-symmetry-rank-two-isotropy.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T113H-metric-variation-control-suite.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T113I-ekn-solid-nonlinear-tail-and-mass.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T113J-icosahedral-phonon-phason-green-operator.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T114-q6-gauge-covariant-cubical-dirac-kaehler.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T115-rgs-curved-clifford-coframe-identity.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T116-nondegenerate-kathara-q6-integral-chain-map.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T117-six-square-mobius-subcomplex-of-q6.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T118-su2-path-transport-wilson-holonomy.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T119-binary-icosahedral-group-and-selected-representations.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T120-mobius-orientation-cocycle-and-independent-su2-fibre.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T121-icosahedral-a5-action-on-q6-clifford-module.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T122-pin-plus-mobius-clifford-transport.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T123-q6-2i-central-character-intertwiner.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T124-frank-read-source-line-tension-atomistic-core.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T124-mixed-tensor-product-3x3prime.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T125-q6-prism-burgers-chain-frank-read-variational-interface.md` | heuristic: HYPOTHESIS | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T126-exact-burgers-conserving-local-reconnection.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T127-variational-energy-acceptance-topology-events.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T128-purcell-swimmer-q6-geometric-control.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T129-a5-equivariance-obstruction-and-calibrated-q6-purcell-map.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T129-q6-cut-project-purcell-shape-map.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T130-q6-discrete-gradients-barycentres-resistance.md` | heuristic: OPEN | C.4 — affine gradient, moment shift and local-drag positivity identities |
| `theorems/T131-q6-phonon-phason-green-kubo-transport.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T132-coupled-phonon-phason-ou-green-kubo.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T133-morandotti-finite-dimensional-kkt-existence-uniqueness.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T134-exact-integration-certification-gap.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T134-morandotti-c0-ipdg-conditional-coercivity.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T135-morandotti-bernstein-neumann-certified-rational-integration.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T136-tetrahedral-volume-moment-reconstruction-ricci-q6.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T137-q6-real-weighted-hodge-green-resolvent.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T137-vesica-piscis-two-circle-hexagon-pi-sqrt3.md` | heuristic: CONDITIONAL | C.1 — exact Vesica chord, area and perimeter geometry |
| `theorems/T138-c6-exact-two-sheet-spin3-decomposition.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T139-supergolden-icosahedron-convex-hull-audit.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T140-icosahedron-q6-incidence-lift.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T141-antipodal-icosahedron-q6-lift.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T142-vesica-antipodal-six-state-mixing.md` | heuristic: CONDITIONAL | C.6 — exact six-state antipodal mixing blocks |
| `theorems/T143-vesica-q6-isometric-antipodal-embedding.md` | heuristic: CONDITIONAL | C.7 — isometric zero-extension conditional on archived XOR-7 involution |
| `theorems/T143A-antipodal-equivariance-minimal-so3-su2-connection.md` | heuristic: HYPOTHESIS | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T143C-clifford-symmetry-fibre-operator.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T143D-antitwin-isospectrality-normal-operator.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T144-2i-molien-cumulative-hilbert-odd-degree-correspondence.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T145-square-reflection-prism-biverse-rgs-carrier.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T146-dodecahedral-dual-q6-barycentre-spectral-audit.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T146-q6-ivm-psu-spinorial-lift.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T147-golden-tangential-spectrum-fibonacci-period-two.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T147-spinorial-rgs-q6-spin6-dirac-antitwin.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T148-elliptic-order-three-fibonacci-period-two-singularity.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T148-psu-antitwin-chiral-fluid-gauge.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T149-q6-clifford-graph-dirac-spectrum.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T149-supergolden-dodecahedral-whitney-hodge.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T149-symmetric-fibonacci-fricke-period-three-period-six-orbits.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T150-d6-fibonacci-hexagram-antipodal-two-sheet-correspondence.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T151-spectral-expectation-weights-state-selection.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T152-mckay-ade-calabi-yau-crepant-resolutions.md` | heuristic: PROVED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T153-pyramid-cuboctahedron-rhombic-dodecahedron-j-complex-connection.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T154-in2infinity-extended-jitterbug-audit.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T154-rgs-spatial-coframe-constraint-splitting.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T155-dodecahedral-gauss-map-levi-civita-hodge.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T155-rhombic-cuboctahedron-snub-cube-transition.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T156-h4-600cell-molien-green-comparison.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T156-rhombicuboctahedron-snub-cube-incidence.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T156-vesica-mobius-elastic-farey-half.md` | heuristic: CANDIDATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T157-2i-cayley-600cell-exact-spectrum.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T157-full-covariant-whitney-curvature.md` | heuristic: NUMERICALLY_VERIFIED | F.3 — exact curvature-defect composition; finite link model |
| `theorems/T157-vertex-fixed-metric-obstruction-jitterbug.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T158-c6-subgroups-and-restrictions.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T158-exact-molien-green-spectral-transform.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T158-interior-pullback-covariant-whitney.md` | heuristic: NUMERICALLY_VERIFIED | F.3 — numerical interior-transport mass audit only |
| `theorems/T158-standard-snub-cube-twist-angle.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T159-curved-feec-mesh-refinement.md` | heuristic: NUMERICALLY_VERIFIED | F.3 — numerical four-level spectral refinement only |
| `theorems/T159-full-molien-periodic-green.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T159-vertex-fixed-metric-obstruction-jitterbug.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T160-covariant-gradient-galerkin.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T160-covariant-whitney-commuting-defect.md` | UNREGISTERED — absent from current master register | F.3 — numerical finite-difference commutator only |
| `theorems/T160-standard-snub-cube-twist-angle.md` | heuristic: NUMERICALLY_VERIFIED | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T160-vesica-frame-naturality.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T161-q6-ivm-rhombic-triacontahedron-lorentzian-spin-lift.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T162-q6-barycentric-gradient-lorentzian-lift.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T162-refined-covariant-whitney-commuting-defect.md` | UNREGISTERED — absent from current master register | F.3 — numerical near-first-order scaling only |
| `theorems/T163-q6-golden-cut-project-lorentzian-4complex.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T164-quaternionic-three-branch-spin-resolution.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T165-biquaternionic-lorentzian-spin-lift.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T166-q6-vertex-link-pl-obstruction.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T167-q6-square-complex-4d-handlebody-thickening.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T168-q6-deterministic-square-attaching-words.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T169-q6-lorentzian-sl2c-cartan-links.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/T170-q6-4skeleton-homological-manifold-obstruction.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/TSMR-C-I_iching_golden_q6_lift.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/TSMR-C_cumulative_morphodynamics.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/TSMR-F_multifractal_morphological_equation.md` | heuristic: CANDIDATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/TSMR-H_half_balance_fractal_pentagon.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/TSMR-I_singular_cumulative_pentagonal_lift.md` | heuristic: CONDITIONAL | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/number_theory/gauss_phase_cyclotomic_intersection_q5_q7_q13.md` | UNREGISTERED — absent from current master register | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/spectral/mckay_affine_e8_binary_icosahedral.md` | heuristic: OPEN | Pending card-level dependency review; not yet classified for inclusion or exclusion. |
| `theorems/spectral/poincare_s3_2i_multiplicities.md` | heuristic: EXACT_CERTIFICATE | Pending card-level dependency review; not yet classified for inclusion or exclusion. |

## 3. Unregistered live records (27)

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

## 4. Article release rule

A row marked with an appendix reference means proof text or a numerical/open-boundary discussion has been added; it does not mean the entire source card has been exhausted. Every remaining row is pending a card-level dependency decision. Before release:

1. regenerate/reconcile the primary register so all 311 live files are represented;
2. inspect the full source card and its proof/test/artifact references;
3. assign each record a final disposition: core proof, standard law, exact certificate, numerical result, conditional/candidate/open, or independent/out of scope;
4. for every included result, verify that the article reproduces all hypotheses and the complete derivation needed downstream;
5. reconcile the 14 companion catalogue entries and S01–S51 against the same dependency closure;
6. retain the distinction between proof dependencies and thematic/index links.

No aggregate status count is used as evidence in this ledger.
