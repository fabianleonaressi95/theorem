# Computational verification and reproducibility manifest

**Prepared for Stergios Pellis — 3 December 2026**  
**Status:** manifest of repository-backed calculations and required independent reruns. This note does not claim that scripts were executed during preparation of this dossier.

## 1. Reproducibility policy

Every numerical claim must be accompanied by (i) source data or exact construction, (ii) script and command, (iii) software/runtime assumptions, (iv) raw output or certificate, and (v) a clear distinction between exact arithmetic and floating-point evidence.

A passing test verifies the implemented assertion under its declared inputs. It does not prove a broader theorem or validate a physical interpretation.

## 2. Existing Pellis-collaboration source files

| Subject | Repository file | Role |
|---|---|---|
| Poincaré scalar spectrum | `collaborations/pellis/01_exact_scalar_spectrum_poincare_sphere.md` | Formula, invariant ring, exact character cross-check |
| PRISM/Kathara/Krist-All | `collaborations/pellis/02_prism_kathara_kristall_multidimensional.md` | Product graph, cycle-cover construction, provenance audit |
| Geometric operators | `collaborations/pellis/03_geometric_self_adjoint_operators.md` | Finite/continuum operator distinctions |
| Pellis functions/GSR | `collaborations/pellis/04_pellis_functions_golden_spheres_resonance.md` | Exact algebra, numerical audit, operator requirements |
| Q6/Green–Kubo synthesis | `collaborations/pellis/05_q6_green_kubo_liouville_golden_synthesis.md` | Q6 spectra, gradients, OU and response benchmarks |

## 3. Existing scripts and tests explicitly referenced by the source notes

### PRISM 108-cycle certificate

```bash
python scripts/audit_prism_108_cycles.py
python -m pytest tests/test_prism_108_cycles.py -q
```

The script checks the declared product-graph adjacency, cycle simplicity and closure, pairwise vertex-disjointness, and exact coverage of all 69,120 states. The optional certificate output is:
```bash
python scripts/audit_prism_108_cycles.py --include-cycles --output reports/prism_108_cycles_certificate.json
```
This verifies the newly constructed cover, not the historical provenance of a previously reported cycle family.

### Poincaré sphere scalar spectrum

The scalar-spectrum note identifies the exact invariant coefficient formula and an A1/T035 workflow. The character recurrence and integer coefficient count agree for degrees 0 through 120. Before external circulation, rerun the exact audit from the source note and preserve its raw output and environment. The two routes share the declared T035 group data; they are independent calculations, not independent reconstructions of the group.

### Q6 graph and operator identities

The source notes refer to theorem records T099, T108, T114, T117 and T130, together with the verification suite `verification/Q6_LAW_SUITE.md`. These provide the mathematical specifications and tests to inspect. Do not infer that every theorem record is exercised by one test suite.

## 4. Results that must remain labelled as claims or open provenance

The following are not to be presented as independently reproduced until the source data and deterministic generator are supplied:
- the historical 11,725 Krist-All equivalence classes;
- the historical residual approximately \(5.22\times10^{-16}\);
- the historical matrix/operator \(K\) and its claimed polynomial identity, unless the exact matrix and basis are provided;
- identification of the constructive PRISM 108-cycle cover with Pellis's historical “distinguished” cycles;
- any physical resonance weights or fine-structure derivation.

A residual without the matrix, norm, normalization, precision and arithmetic type is not a reproducible certificate.

## 5. Required independent verification protocol

For every finite matrix or operator:
1. publish matrix dimensions, basis ordering, coefficient field and SHA-256;
2. retain exact integer/rational/algebraic arithmetic where possible;
3. if floating point is unavoidable, publish precision, scaling, conditioning and residual norms;
4. compare at least two mathematically distinct constructions where feasible;
5. add tests for invariance, symmetry, rank/nullity, spectral multiplicities and boundary cases;
6. store raw machine-readable output with the source commit.

For a proposed continuum limit, publish mesh/refinement sequence, comparison maps, discrete energy forms, candidate limit form, weak-liminf and recovery-sequence evidence, and separate numerical convergence plots from the proof.

## 6. Open tests for a future Pellis operator

The following test suite does not yet exist as a completed result; it is a proposed acceptance checklist:
- symmetry/Hermiticity on a core;
- density and domain specification;
- deficiency indices or an applicable essential-self-adjointness theorem;
- spectral-projection compatibility;
- group equivariance;
- convergence under refinement;
- stability under mesh/order changes;
- independent derivation of state/weight selection.

## 7. Suggested clean-room rerun

From the repository root:
```bash
python -m pytest verification tests -q
python scripts/audit_prism_108_cycles.py
```
Record Python and dependency versions, platform, git commit, test output and generated certificate hashes. This is a suggested run plan, not a report of a completed run.