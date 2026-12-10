# Kernel-64 source-incidence data contract

**Purpose.** Define the minimum source-first input and reproducible audit for the F2 obligation in `KERNEL64_Q6_FALSIFICATION_PROGRAM.md`.

**Critical boundary.** No source incidence table is currently established by the published kernel-64 description. This contract does not manufacture one. The included test fixture is synthetic and is explicitly not evidence about François Mathieu's aggregates.

## 1. Source boundary and input format

The located kernel-64 manuscript passage describes the second proton screening and the enlarged `2ℓ` surface mesh. It does not specify a 64-vertex graph or any square/cube incidence. Consequently, the screening formula must not be used to manufacture a combinatorial structure.

A JSON dataset must contain:

- `provenance.document`: exact source document identifier/title;
- `provenance.version`: version/date/hash sufficient to freeze the source;
- `provenance.extraction_method`: how labels and incidences were obtained;
- `vertices`: 64 unique source aggregate identifiers (strings or objects with an `id`);
- `edges`: undirected pairs of source identifiers, each pair listed once;
- `square_faces`: required field containing ordered 4-tuples of vertex identifiers, where the order follows the boundary cycle. Use `[]` only if the source explicitly states that no square faces are present. An omitted field means the incidence data are incomplete, not that the source has zero faces.

Do not use binary six-bit labels, Gray codes, Q6 adjacency, or Q6 face lists as extraction rules unless the source independently states them. If source notation uses directed or weighted relations, preserve that raw information in a separate source file and document the normalization before creating this JSON.

## 2. Validator

Run:

```bash
python3 scripts/audit_kernel64_source_incidence.py path/to/source_incidence.json
python3 -m pytest tests/test_kernel64_source_incidence.py
```

The validator requires exactly 64 unique source identifiers and checks edge validity, connected components, degree sequence, bipartiteness, cycle rank, square boundary validity and duplicate square incidences. It distinguishes an omitted `square_faces` field (`INCOMPLETE_SOURCE_DATA`) from an explicit empty list (`[]`). It reports whether the coarse counts ((64,192,240)) match the Q6 target, but explicitly does not treat matching counts as an isomorphism certificate.

## 3. Interpretation of outcomes

- `INVALID_INPUT`: malformed or internally inconsistent source data (including a vertex count other than 64).
- `INCOMPLETE_SOURCE_DATA`: required source incidence field omitted; no zero-incidence conclusion is inferred.
- `EXACT_CERTIFICATE`: exact finite checks passed for the supplied dataset only.
- Counts different from Q6: a direct obstruction to the corresponding count-preserving identification.
- Counts equal to Q6: only a necessary coarse condition; graph isomorphism and then face-incidence/cell-complex compatibility still require separate certificates.

## 4. Current result

No original source adjacency or square-incidence dataset is bundled here. Therefore the source-specific F2 result remains **OPEN**. The validator and synthetic regression tests establish only that the intake pipeline works on controlled examples. They do not establish that kernel-64 is Q6.
