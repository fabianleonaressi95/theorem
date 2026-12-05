# Explicit theorem dependency audit — 5 December 2026

**Source snapshot:** primary repository branch `audit/explicit-dependency-metadata-2026-12-05`, commit `8c12daf23b7b763c0d473a15668e5704f6292f52`.

**Scope:** dependency declarations in explicit card-header metadata only. Prose mentions, comparisons, bibliography entries and examples are not dependencies.

## Result

| Measure | Count |
|---|---:|
| Theorem Markdown cards scanned | 311 |
| Explicit dependency references | 188 |
| Resolved to exact theorem paths | 185 |
| Ambiguous references | 0 |
| Unresolved references | 3 |

The regenerated `docs/THEOREM_MASTER_REGISTER.csv` has one 19-column header, 311 rows and 311 unique theorem paths. Its `dependencies` field now contains exact `theorems/...` paths, plus explicit `unresolved:T095` markers where no target card exists. Incidental ID mentions are excluded.

## Exact disambiguation changes

The source-card metadata now uses Markdown links to exact theorem files for the previously colliding references. This includes:
- T010: the Rumin spectral-reduction link is pinned to `T010-rumin-spectrum-poincare-sphere.md`.
- T016: the spinorial Q6 cards link separately to the general Nielsen–Ninomiya hypotheses card and the Q6 finite-graph audit.
- T021/T024 and the Rumin/Molien chain: the torsion, Reynolds-projector and operator-convention records are linked to their distinct files.
- T070, T099, T129, T137 and the Q6/IVM/Spin(6)/2I/600-cell chain: the relevant cards are linked by full path, not display ID alone.
- Letter-suffixed identifiers such as T113-A, T113-D and T113-G are retained and resolved through their unique record-key paths.
- An explicit numeric range includes all current cards with display IDs in that inclusive range. Thus S011's T091–T107 range expands to all three T099 records; this is range membership, not a claim that the three are logically necessary premises.

## Remaining unresolved reference: T095

No current theorem card with display ID T095 exists in the 311-card tree. The unresolved references are:
1. `theorems/S011-fdt-density-cone-riemann-cartan-kathara-maxwell.md` — included by the broad T091–T107 range;
2. `theorems/T096-airy-strain-holonomy-nonidentifiability.md` — explicitly described as the Morandotti two-core source adapter;
3. `theorems/T097-barycentric-kinematic-frank-burgers-law.md` — included in the T093–T095 Cartan transport/two-core adapter range.

No nearby card has been substituted. The missing target must be recovered from repository history or formally documented as deleted/superseded before these three references can be closed.

## Generator and checker

- `scripts/audit_explicit_dependencies.py` parses only declared header metadata, resolves exact Markdown links, expands explicit numeric ranges, preserves letter suffixes and reports ambiguity/unresolved references.
- `scripts/build_theorem_register.py` now uses that audit; it no longer treats every T### occurrence in the body as a dependency.
- `scripts/check_theorem_register.py` validates exact dependency paths and reports unresolved/ambiguous declarations as warnings.
- Workflow `explicit-dependency-audit` run [#47551141772](https://github.com/fabianleonaressi95/theorem/actions/runs/47551141772) succeeded: 8 tests passed, register regenerated, checker reported 0 errors and 73 warnings. Three warnings are the unresolved T095 references; remaining warnings are pre-existing source-reference / duplicate-ID diagnostics and are not dependency ambiguities.

**Epistemic boundary:** these are declared-reference provenance links. They do not establish logical entailment, theorem necessity, proof use, or a mathematical implication. No theorem status is promoted by this audit.