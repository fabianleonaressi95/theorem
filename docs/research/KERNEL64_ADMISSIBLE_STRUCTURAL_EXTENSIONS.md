# Kernel-64: formal semantics of admissible structural extensions

**Status:** exact logical framework; source-specific incidence data remain **OPEN**.  
**Scope:** distinguish the published aggregate-count statement from additional combinatorial, cellular, and spin-foam structures.

## 1. Source datum and non-datum

The source statement currently available to this project supports an aggregate count of 64, obtained from the stated scale ratio
\[
\left(\frac{2\ell}{\ell/2}\right)^3=4^3=64.
\]
The available source clarification (François Mathieu, 10 December 2026) says that the published model does not provide an aggregate-level indexing scheme, an adjacency matrix, or an incidence table, and does not establish a map from these aggregates to vertices of an EPRL 2-complex.

Accordingly, the source-level datum is a cardinality statement. It does **not** presently specify:
- a distinguished set of 64 named aggregate identifiers;
- an adjacency relation;
- a degree sequence, graph metric, or bipartition;
- square/face incidences or higher-dimensional cells;
- orientations, representation labels, intertwiners, amplitudes, or boundary data;
- a map from aggregates to cells of a spin-foam 2-complex.

The number 64 alone must not be used to manufacture any of these missing data.

## 2. Abstract carrier versus source indexing

For mathematical discussion one may introduce an abstract carrier
\[
V_{64}:=\{1,2,\ldots,64\}.
\]
This is a choice of names for 64 placeholders, not a recovered source indexing. Any permutation of these names describes the same unlabelled carrier. No element of \(V_{64}\) may be identified with a physically distinguished aggregate unless an independent source convention supplies that identification.

The distinction is important: an abstract carrier is enough to state extension problems, but not enough to claim that a particular labelled incidence dataset was present in the original construction.

## 3. Non-identifiability theorem for graph extensions

Let \(V_{64}\) be the abstract carrier and consider undirected simple graphs with this vertex set. There are
\[
\binom{64}{2}=2016
\]
possible unordered vertex pairs. Each pair can independently be declared an edge or a non-edge. Hence the number of labelled simple graphs on this carrier is exactly
\[
2^{2016}.
\]

**Conclusion.** A cardinality statement \(|V|=64\), by itself, does not determine an adjacency graph. This is a direct counting argument and requires no computational assumptions.

The same conclusion holds a fortiori for richer structures: a graph does not determine a square-face set, and a 2-dimensional incidence structure does not determine a 3-dimensional filling. Any proposed adjacency, face set, or higher-cell set is additional structure and must be introduced as a hypothesis or supported by new source evidence.

This theorem does not assert that all these graphs satisfy any further physical or geometric constraints. It asserts only that cardinality alone selects none of them.

## 4. Typed hierarchy of extensions

Use the following hierarchy. Each level adds data not implied by the preceding level.

### Level 0 — cardinality datum

\[
\mathsf{K}_0=(|V|=64).
\]

This is the currently supported source-level information.

### Level 1 — labelled carrier

\[
\mathsf{K}_1=(V,\ |V|=64).
\]

The carrier is an abstract bookkeeping choice unless source identifiers are supplied.

### Level 2 — graph extension

\[
\mathsf{K}_2=(V,E),\qquad E\subseteq\binom{V}{2}.
\]

The edge set is a declared model input. Degree, connectedness, bipartiteness, cycle rank, and graph isomorphism type are properties to calculate from that input, not consequences of Level 0.

### Level 3 — 2-dimensional incidence extension

\[
\mathsf{K}_3=(V,E,F,\partial_1,\partial_2),
\]
where each face in \(F\) has an explicitly specified boundary cycle in the graph and the chain maps satisfy
\[
\partial_1\partial_2=0.
\]

The face set and its boundaries must be supplied. They cannot be inferred merely from a graph statistic, a drawing, or a target model.

### Level 4 — higher-cell extension

\[
\mathsf{K}_4=(C_0,C_1,C_2,C_3,\partial_1,\partial_2,\partial_3),
\qquad \partial_i\partial_{i+1}=0.
\]

Three-cell boundaries and all incidence data must be explicit. Homology is then computed from these chain groups and maps. A Betti number computed for a candidate complex is a property of that candidate, not automatically of the source aggregates.

### Level 5 — spin-foam/EPRL decoration

A proposed map to a spin-foam model requires, at minimum, a specified 2-complex with its incidence and orientation conventions, together with the relevant labels and amplitude data. The aggregate-to-complex map must be given and checked. A matching number of vertices is not such a map.

## 5. Provenance typing

Every datum in an implementation or paper should carry one of these provenance types:

| Type | Meaning | Permitted claim |
|---|---|---|
| SOURCE | Explicitly stated or tabulated in the cited source | Source-supported datum |
| DERIVED | Follows by a written proof from SOURCE data | Theorem/corollary with proof |
| HYPOTHESIS | Added to define a candidate extension | Conditional model statement |
| COMPUTED | Output of a reproducible calculation on declared input | Certificate about that input |
| UNAVAILABLE | Required source datum not supplied or not recoverable | Open obligation |

A computed result inherits the provenance of its input. In particular, running an exact graph or homology audit on a hypothetical Q6 incidence table yields an exact certificate about that hypothetical table; it does not upgrade the table to SOURCE.

## 6. Comparison and identification criteria

Do not use the word “same” without specifying the equivalence level.

1. **Carrier bijection:** a bijection between two 64-element sets. This says nothing about adjacency.
2. **Graph isomorphism:** a bijection preserving edges and non-edges.
3. **2-complex isomorphism:** a compatible bijection on vertices, edges, and faces preserving all incidence and boundary maps.
4. **Chain-complex isomorphism:** degreewise isomorphisms commuting with boundary operators. This is stronger data than equality of Betti numbers.
5. **Decorated spin-foam equivalence:** additionally preserves the specified orientations, labels, intertwiners, and amplitude conventions, as appropriate to the chosen model.

Equal cardinalities, equal degree sequences, equal face counts, or equal Betti numbers are necessary checks in some settings, but none alone proves the next level of equivalence.

## 7. Source-first intake contract

A source-specific incidence claim may be tested only after the following are supplied with provenance:

- a stable source aggregate identifier for each of the 64 aggregates, or an explicit statement that identifiers are absent;
- the complete edge list, including a declaration that it is exhaustive;
- the complete face list and each face boundary, including a declaration that it is exhaustive;
- orientation and higher-cell boundary data if a 3-complex is claimed;
- the source location, transcription method, and any ambiguity policy.

An omitted field is **incomplete data**, not an empty incidence set. An explicitly empty list is a valid assertion of no incidences and must be tested as such. The validator must never fill missing entries from Q6 or another candidate.

## 8. Falsification protocol

For every proposed extension \(\mathsf K\):

1. freeze its input data and provenance;
2. validate identifiers and incidence references;
3. compute graph and chain-complex invariants from the supplied data;
4. compare with the candidate target only after the source-side object has been independently specified;
5. report the exact level at which equivalence succeeds or fails;
6. retain OPEN if source input or a required map is absent.

A mismatch at any invariant rules out the proposed equivalence at the corresponding level. A match is only a necessary-condition pass unless a full isomorphism or explicit commuting maps are constructed.

## 9. Current application to Q6

Q6 is a fully specified candidate combinatorial object within this project. Its established counts and certificates may be used to test a proposed kernel-64 extension, but they must remain on the candidate side of the comparison.

In particular:
- the Q6 counts \((64,192,240,160)\) describe the Q6 cell structure;
- the Q6 2-skeleton value \(b_2=111\) describes that specified Q6 complex;
- neither statement supplies the missing source-side kernel-64 edge or face incidence data;
- the identification of the original kernel-64 construction with Q6 remains **OPEN**;
- an aggregate-to-EPRL 2-complex correspondence remains **OPEN**.

## 10. Exact status ledger

| Claim | Status |
|---|---|
| The published scale-count formula gives 64 aggregates | SOURCE (as reported in the source clarification) |
| A 64-element abstract carrier can be introduced | DERIVED / definitional |
| There are \(2^{2016}\) labelled simple graphs on a fixed 64-element carrier | DERIVED (exact counting proof) |
| The source determines one of those graphs | OPEN / not supplied |
| The source determines square-face incidences | OPEN / not supplied |
| Q6 has its own specified combinatorial counts | COMPUTED / candidate-side certificates |
| Original kernel-64 is isomorphic to Q6 as a graph or 2-complex | OPEN |
| Original kernel-64 aggregates map to EPRL 2-complex vertices | OPEN |

## 11. Reproducibility and relation to the validator

The source-first validator in scripts/audit_kernel64_source_incidence.py is an intake and consistency checker. It does not infer incidences and does not prove source provenance. Its output must be interpreted together with this hierarchy and the data contract in docs/research/KERNEL64_SOURCE_INCIDENCE_DATA_CONTRACT.md.

The synthetic 6-cube fixture is a software regression fixture only. It is not a reconstruction of the published kernel-64 model and must not be cited as source evidence.

---

**Bottom line.** The mathematically legitimate next step is not to guess the missing graph. It is to define candidate extensions as typed hypotheses, derive their consequences exactly, and keep the source-to-Q6 and source-to-EPRL identifications open until the missing source data or an explicit construction is produced.
