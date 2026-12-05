# Explicit theorem dependency audit — 5 December 2026

**Scope:** declarations in explicit theorem-card header metadata only. Prose mentions, comparisons, bibliography entries and examples are not dependencies.

## Reported source-branch result

The first-stage audit recorded 311 theorem Markdown cards and 188 declared references: 185 resolved to exact paths, zero ambiguous and three unresolved T095 references. This result is retained as a reproducibility target; the repaired parser and register generator rerun the audit from the current tree in CI.

The generated CSV uses exact `theorems/...md` paths for resolved references and explicit `unresolved:T095` markers for missing targets. It does not infer a nearby substitute.

## Disambiguation policy

- Markdown links to theorem cards resolve to their exact target path.
- A bare display ID resolves only if it identifies one current card.
- Letter-suffixed references such as T113-G resolve through a unique record-key prefix (T113G-*).
- An explicitly declared numeric range expands inclusively to all current cards carrying IDs in that range, including duplicate-ID siblings. This is range membership, not a claim that every member is a logically necessary premise.
- Incidental theorem mentions in prose are ignored.

## Remaining unresolved T095 references

The previous audit identified three declarations with no current T095 card:
1. `theorems/S011-fdt-density-cone-riemann-cartan-kathara-maxwell.md` — included by the broad T091–T107 range;
2. `theorems/T096-airy-strain-holonomy-nonidentifiability.md` — described as the Morandotti two-core source adapter;
3. `theorems/T097-barycentric-kinematic-frank-burgers-law.md` — included in the T093–T095 Cartan transport/two-core adapter range.

No neighboring card is substituted. These references should be closed only by recovering the intended record from repository history or documenting it as deleted/superseded.

## Generator, checker and validation

- `scripts/audit_explicit_dependencies.py` parses declared metadata, resolves exact paths, expands explicit numeric ranges, preserves letter suffixes and reports ambiguity/unresolved references.
- `scripts/build_theorem_register.py` consumes that audit; it no longer scans every T### occurrence in card prose.
- `scripts/check_theorem_register.py` validates exact dependency paths and reports unresolved/ambiguous declarations as warnings.
- The dedicated workflow regenerates the canonical CSV/Markdown register, runs parser tests, runs the audit and validates register integrity.

## Epistemic boundary

These are source-declared provenance links. They do not establish logical entailment, theorem necessity, proof use, or a mathematical implication. No theorem status is promoted by this audit.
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
