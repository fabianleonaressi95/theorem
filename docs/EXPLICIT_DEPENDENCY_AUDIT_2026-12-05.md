# Explicit theorem dependency audit — 5 December 2026

**Source snapshot:** primary repository branch `fix/register-explicit-dependency-paths-2026-12-05`, successfully audited at commit `a44ac2a1a279110df7d673bf42093ef0afa0a847`. The regenerated CSV was committed as `a534d3c41ca325a6f4a88793b844fa11d1020fd3`.

**Scope:** dependency declarations in explicit card-header metadata only. Prose mentions, comparisons, bibliography entries and examples are not dependencies.

## Result

| Measure | Count |
|---|---:|
| Theorem Markdown cards scanned | 311 |
| Explicit dependency references | 185 |
| Resolved to exact theorem paths | 185 |
| Ambiguous references | 0 |
| Unresolved references | 0 |

The regenerated `docs/THEOREM_MASTER_REGISTER.csv` has one 19-column header, 311 rows and 311 unique theorem paths. Its `dependencies` field contains exact `theorems/...` target paths only. No incidental body mentions or unresolved display-ID tokens remain.

## Exact disambiguation and T095 disposition

The source-card metadata now uses Markdown links to exact theorem files for the previously colliding references. This includes:
- T010: the Rumin spectral-reduction link is pinned to `T010-rumin-spectrum-poincare-sphere.md`.
- T016: the spinorial Q6 cards link separately to the general Nielsen–Ninomiya hypotheses card and the Q6 finite-graph audit.
- T021/T024 and the Rumin/Molien chain: the torsion, Reynolds-projector and operator-convention records are linked to their distinct files.
- T070, T099, T129, T137 and the Q6/IVM/Spin(6)/2I/600-cell chain: the relevant cards are linked by full path, not display ID alone.
- Letter-suffixed identifiers such as T113-A, T113-D and T113-G are retained and resolved through their unique record-key paths.
- Explicit numeric ranges include every current card with a display ID in the inclusive range; S011's T091–T107 range includes all three T099 records.

**T095 was not a theorem card.** The historical branch `feat/T095-morandotti-core-holonomy-coupling` led to merged PR [#167](https://github.com/fabianleonaressi95/theorem/pull/167) on 11 November 2026. That PR did not create `theorems/T095-*.md`; it implemented the prescribed two-core source adapter inside [T094](https://github.com/fabianleonaressi95/theorem/blob/main/theorems/T094-se2-holonomy-morandotti-audit.md) and added `data/morandotti_two_core_core_holonomies.json`. The subsequent [PR #169](https://github.com/fabianleonaressi95/theorem/pull/169) added T097, which references the T093–T095 range, but its file list likewise contains no T095 theorem card.

The three stale T095 references were corrected:
- S011's broad range now skips the nonexistent T095 identifier (`T091–T094, T096–T107`).
- T096 now links directly to T094 and the prescribed two-core JSON fixture.
- T097 now links directly to T094 and the same fixture; its body no longer attributes the adapter to a nonexistent T095 card.

The evidence boundary in T094 remains unchanged: the fixture contains prescribed benchmark charges, not holonomies extracted from a solved finite-element defect mesh.

## Generator and checker

- `scripts/audit_explicit_dependencies.py` parses only declared header metadata, resolves exact Markdown links, expands explicit numeric ranges and preserves letter suffixes.
- `scripts/build_theorem_register.py` uses that audit; it no longer treats every T### occurrence in the body as a dependency.
- `scripts/check_theorem_register.py` validates exact dependency paths.

## Validation

- Workflow [#47552869691](https://github.com/fabianleonaressi95/theorem/actions/runs/47552869691): success.
- 8 tests passed.
- Audit output: 311 cards, 185 declarations, 185 exact-path resolutions, zero ambiguous and zero unresolved.
- Register checker: 0 errors and 70 warnings. The remaining warnings are pre-existing source-reference / duplicate-display-ID diagnostics, not dependency-resolution warnings.

**Epistemic boundary:** these are declared-reference provenance links. They do not establish logical entailment, theorem necessity, proof use, or a mathematical implication. No theorem status is promoted.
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
