# T262 — executed T261 results register

This appendix records the first executed T261 pass on PR #1599 (`research/devin-t261-kristall-arithmetic`, HEAD `ab666976`). It is a results register, not a new proof and not a merge request.

## Executed scope

Command:

```bash
PYTHONPATH=. python3 scripts/audit_t261_consumed_dependencies.py
python3 -m unittest tests.test_t261_kristall_arithmetic tests.test_t261_consumed_dependencies -v
```

Result: `research/T261_CONSUMED_DEPENDENCIES.json` reports `verification.result = PASS`, `all_exit_zero = true`, `count = 55`, `known_blockers = 7`. The unittest run reports `8 tests OK`.

## Claim → source → proof/test → state

| Claim | Source | Proof/test | State |
|---|---|---|---|
| Eisenstein norms `N(1-ω)=3`, `N(2-ω)=7`, `7=(2-ω)(2-ω²)` | `scripts/audit_t261_kristall_arithmetic.py`, `audits/vesica_eisenstein_c6_kappa7_bridge.py` | T261 foundation unittest + consumed audit `vesica_eisenstein_c6_kappa7` | `EXACT_CERTIFICATE` |
| Gaussian sector `N(1+i)=2` for `√2` | `scripts/audit_t261_kristall_arithmetic.py` | T261 foundation unittest | `EXACT_CERTIFICATE` |
| Dirichlet character mod 5 is multiplicative quartic on units; Davenport–Heilbronn `√5` parameter is numerical | `scripts/audit_t261_kristall_arithmetic.py`, `scripts/audit_davenport_heilbronn_mod7_characters.py`, `audits/davenport_heilbronn_kappa_fields.py` | T261 foundation unittest + consumed audits | `EXACT_CERTIFICATE` for character; `NUMERIC`/`OPEN` for DH functional equation and zeros |
| Q6 partition `1+7+7+49`, edge total 192, face counts 48/48/144 | `scripts/audit_q6_49_davenport_heilbronn_sqrt7.py`, `scripts/audit_q6_deviation_partition.py` | consumed audits | `EXACT_CERTIFICATE` for counts; `CONDITIONAL` for irrep reading |
| Zeckendorf Candidate Z is bijective on valid length-4 strings but tautological; canonical sector/group-law coding remains open | `scripts/audit_q6_zeckendorf_map.py`, `scripts/audit_zeckendorf_nontautological.py`, `scripts/audit_zeckendorf_automaton.py` | consumed audits | `EXACT_CERTIFICATE` for coding; `OPEN` for canonical Q6 law |
| Leibniz/Zernike/Hodge polynomial identities | `research/audits/audit_zeckendorf_zernike_leibniz_hodge.py` | consumed audit | `EXACT_CERTIFICATE` with explicit `LIMIT` |
| Fibonacci/golden-ratio Q6 assets | `scripts/audit_t245_fibonacci_q6_triplets.py`, `scripts/audit_spacetime_fibonacci_q6.py`, `scripts/audit_t112_golden_kthny.py`, `scripts/audit_t139_supergolden_icosahedron.py`, `scripts/audit_q6_golden_zonotope_t161.py`, `scripts/audit_zeta15_minkowski.py`, `experiments/q6_golden_superaurea_cuboid_sphere_audit.py` | consumed audits | mixed `EXACT_CERTIFICATE`/`NUMERIC`/`CONDITIONAL`; no global unification claimed |
| Gradient/barycentre/Kristall transport | `scripts/audit_64tg_t098_gradient_barycentre_bridge.py`, `audits/q6_barycentric_gradient_bridge.py`, `scripts/audit_t257_bg_gradient_barycentre.py`, `scripts/audit_t170_extended_jitterbug_barycentric_gradient.py`, `scripts/audit_t146_dodecahedron_q6_dual_barycentre.py`, `scripts/audit_q6_t218_gradient_barycenter.py`, `scripts/audit_q6_t219_relative_dual_gradient.py`, `scripts/audit_t160_covariant_gradient_energy.py` | consumed audits | mixed `EXACT`/`NUMERIC`; continuum/spectral convergence remains `OPEN` |
| Q6 Hodge/Laplacian/Kirchhoff operators | `scripts/audit_q6_cell_hodge.py`, `audit_q6_cubical_hodge.py`, `audit_q6_full_cubical_hodge.py`, `audit_q6_cubical_chain_complex.py`, `audit_q6_cup_product.py`, `audit_q6_hodge_dirac.py`, `audit_q6_covariant_hodge.py`, `audit_q6_curvature_hodge_dirac.py`, `audit_q6_whitney_hodge_transport.py`, `audit_q6_feec_pullback_hodge_energy.py`, `audit_q6_hodge_anisotropic_mass.py`, `audit_q6_su2_link_laplacian.py`, `audit_q6_t208_psu_hodge.py`, `audit_t086_hodge_projection.py`, `audit_t087_covariant_hodge.py`, `audit_qat_rgs_kirchhoff_fluid_gauge.py`, `audit_q6_barycenter_duality.py`, `audit_vesica_p1_gradient_operator.py`, `audit_q6_cmr_barycentric.py`, `audit_q6_cmr_incidence.py`, `audit_dodecahedron_q6_chain_map.py`, `audit_c60_q6_bridge.py`, `audit_c60_q6_vertex_bijection.py`, `audit_icosahedral_q6_mixed_representation.py`, `audit_h3_d6_q6_lorentzian.py`, `audit_mathieu_kernel64_q6.py` | consumed audits | executed; individual epistemic labels remain inside each audit; no common Kristall operator proved |

## Documented blockers

- `scripts/audit_t162_refined_covariant_whitney_commuting_defect.py`: executed manually, exceeded 120s; recorded as `EXECUTED_TIMEOUT`, not promoted.
- Missing script paths in this checkout: `audit_q6_boundary_operators.py`, `audit_q6_cubical_betti_exact.py`, `audit_q6_divisor_incidence.py`, `audit_q6_delta_complex_orientation.py`, `audit_q6_cubical_refinement_poset.py`.
- `scripts/audit_rgs_q6_hodge_scaling.py`: requires `--input/--output`; not executed without certified inputs.

## Guardrails

- No certified inputs #1591/#1593/#1594/#1596/#1597/#1598 were modified.
- No `sorry`, no promotion of numerical results to theorems, no global immersion inferred from dimension/cardinality coincidences.
- Dirichlet eta remains distinct from Dedekind eta; classic Jitterbug remains distinct from Extended Jitterbug.
