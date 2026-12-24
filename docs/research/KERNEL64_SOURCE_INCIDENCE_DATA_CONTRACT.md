# Kernel-64 source-incidence data contract

**Purpose.** Define the minimum source-first input and reproducible audit for the F2 obligation in `KERNEL64_Q6_FALSIFICATION_PROGRAM.md`.

**Critical boundary.** The source-side description and the author's clarification provide the scale-derived cardinality but no aggregate-level adjacency matrix or square-incidence table. This contract does not manufacture one. The included test fixture is synthetic and is explicitly not evidence about François Mathieu's aggregates.

## 1. Input format

A JSON dataset must contain:

- `provenance.document`: exact source document identifier/title;
- `provenance.version`: version/date/hash sufficient to freeze the source;
- `provenance.extraction_method`: how labels and incidences were obtained;
- `vertices`: exactly 64 unique source aggregate identifiers (strings or objects with an `id`);
- `edges`: undirected pairs of source identifiers, each pair listed once;
- `square_faces`: an explicit list of ordered 4-tuples of vertex identifiers, where the order follows the boundary cycle. An explicitly empty list is different from an omitted field.

Do not use binary six-bit labels, Gray codes, Q6 adjacency, or Q6 face lists as extraction rules unless the source independently states them. If source notation uses directed or weighted relations, preserve that raw information in a separate source file and document the normalization before creating this JSON.

## 2. Validator

Run:

```bash
python3 scripts/audit_kernel64_source_incidence.py path/to/source_incidence.json
python3 -m pytest tests/test_kernel64_source_incidence.py
```

The validator requires exactly 64 unique source identifiers and rejects an omitted `square_faces` field rather than silently treating it as an empty list. It checks edge validity, connected components, degree sequence, bipartiteness, cycle rank, square boundary validity and duplicate square incidences. It distinguishes an omitted face list (`INCOMPLETE_SOURCE_DATA`) from an explicitly empty list. It reports whether the coarse counts ((64,192,240)) match the Q6 target, but does not treat matching counts as an isomorphism certificate.

## 3. Interpretation of outcomes

- `INVALID_INPUT`: malformed or internally inconsistent source data (including a vertex count other than 64).
- `INCOMPLETE_SOURCE_DATA`: required source incidence field omitted; no zero-incidence conclusion is inferred.
- `EXACT_CERTIFICATE`: exact finite checks passed for the supplied dataset only.
- Counts different from Q6: a direct obstruction to the corresponding count-preserving identification.
- Counts equal to Q6: only a necessary coarse condition; graph isomorphism and then face-incidence/cell-complex compatibility still require separate certificates.

## 4. Current result

The author's clarification confirms that no original aggregate adjacency or incidence table is supplied in the published model. Therefore the source-specific F2 result remains **OPEN**. The validator and synthetic regression tests establish only that the intake pipeline works on controlled examples. They do not establish that kernel-64 is Q6.
