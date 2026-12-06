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
