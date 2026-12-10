# Kernel-64: explicit competing structural hypotheses

**Classification:** candidate models / conditional consequences.  
**Source status:** the published kernel-64 construction currently supports the aggregate count 64, but does not supply an aggregate indexing, adjacency list, face-incidence table, or aggregate-to-EPRL map. None of the hypotheses below is promoted to source fact.

## 1. Problem and admissibility rule

We seek a structure on 64 aggregate placeholders. Introduce an abstract carrier
\[
V=\{0,1,2,3\}^3,\qquad |V|=4^3=64.
\]
This coordinate labelling is a modelling choice motivated by the factorisation \(64=4^3\); it is not claimed to be the source's missing aggregate indexing.

A candidate is admissible as a mathematical hypothesis if it specifies all its additional data and its consequences can be calculated without borrowing missing incidences from another candidate. A candidate is source-supported only if independent source evidence supplies the corresponding data.

We compare three hypotheses. They are alternatives, not simultaneous conclusions.

## 2. Hypothesis H1 — periodic four-by-four-by-four aggregate lattice

### Definition

Take \(V=(\mathbb Z/4\mathbb Z)^3\). Join two vertices when they differ by \(+1\) or \(-1\) modulo 4 in exactly one coordinate. This gives the graph
\[
G_{\mathrm{per}}=C_4\square C_4\square C_4.
\]
Equip it with the standard product cubical cell structure: coordinate squares are 2-cells and coordinate cubes are 3-cells.

### Exact consequences

- vertices: \(f_0=4^3=64\);
- edges: \(f_1=3\cdot4^3=192\);
- every vertex has degree 6;
- the graph is connected and bipartite;
- coordinate square faces: \(f_2=3\cdot4^3=192\);
- coordinate 3-cells: \(f_3=4^3=64\);
- Euler characteristic of the full cubical 3-torus: \(64-192+192-64=0\);
- homology of the full space \(T^3\): Betti numbers \((b_0,b_1,b_2,b_3)=(1,3,3,1)\).

The last line is the homology of the full periodic cubical 3-torus, not of its 2-skeleton alone.

### Interpretation

H1 is the most literal periodic-lattice reading of \(4^3\). It explains the 64 count and gives a natural degree-six graph, but its standard product cellulation has 192 squares and 64 cubes, not the Q6 counts 240 and 160.

### Falsification tests

H1 is falsified as the source model if independently recovered source data contradict any defining feature: periodic coordinate structure, nearest-neighbour adjacency, 192 edges, 192 product squares, or 64 product cubes. Merely observing 64 aggregates or degree six does not confirm H1.

## 3. Hypothesis H2 — Q6 cubical candidate

### Definition

Take the project's specified Q6 cubical structure, with its own vertex, edge, square, and 3-cell incidence data. Do not define those incidences by transporting the H1 lattice structure.

### Candidate-side exact data

The current Q6 certificates record:
\[
(f_0,f_1,f_2,f_3)=(64,192,240,160).
\]
Its 1-skeleton is connected, 6-regular, and bipartite, with cycle rank
\[
192-64+1=129.
\]
The specified Q6 2-skeleton has Euler characteristic
\[
\chi(Q6^{(2)})=64-192+240=112
\]
and \(b_2=111\) (with \(b_0=1,b_1=0\)).

These are properties of the Q6 candidate and its declared incidence data. They are not yet source-side kernel-64 facts.

### Interpretation

H2 is a richer candidate than H1. It retains the same coarse 1-skeleton counts while adding 48 more square 2-cells and 96 more 3-cells than the standard periodic product cellulation:
\[
240-192=48,\qquad 160-64=96.
\]
Thus the distinction between H1 and H2 is not visible from the vertex count, edge count, degree sequence, or bipartition alone. It lies in the higher incidence structure.

### Falsification tests

H2 as a source identification requires independently supplied source incidences and an explicit isomorphism preserving vertices, edges, square boundaries, and higher-cell boundaries. Matching \((64,192,240,160)\) is a necessary count check, not an isomorphism proof. Matching only \((64,192)\) is weaker still.

## 4. Hypothesis H3 — graph-only six-regular bipartite aggregation

### Definition

Assume only that the 64 aggregates form the vertices of a connected, simple, bipartite, 6-regular graph. Do not assume a preferred embedding, coordinate system, square faces, or 3-cells.

The handshake lemma forces
\[
|E|=\frac{64\cdot6}{2}=192.
\]
If the graph is connected, its cycle rank is
\[
|E|-|V|+1=129.
\]

### Interpretation

H3 deliberately stops at graph level. It is the weakest of the three structured hypotheses and avoids pretending that a graph determines a cellulation.

The existing F1 counterexample is decisive against identification from coarse graph statistics: a 64-vertex bipartite 6-regular graph can share the same vertex and edge counts as Q6 while having a different number of simple 4-cycles (the recorded witness has 640 rather than 240). Therefore these coarse conditions do not identify Q6.

### Falsification tests

H3 is falsified by source adjacency data that fail simplicity, connectedness, bipartiteness, or 6-regularity. It is not confirmed as a 2-complex by any graph-only test; faces and higher cells remain unspecified.

## 5. Side-by-side predictions

| Feature | H1 periodic product | H2 Q6 candidate | H3 graph-only |
|---|---:|---:|---:|
| Vertices | 64 | 64 | 64 |
| Edges | 192 | 192 | 192 if 6-regular |
| Degree | 6 | 6 | 6 by hypothesis |
| Connected | yes | yes | yes by hypothesis |
| Bipartite | yes | yes | yes by hypothesis |
| Square 2-cells | 192 | 240 | unspecified |
| 3-cells | 64 | 160 | unspecified |
| Full-space topology | \(T^3\) | Q6 candidate-specific | unspecified |
| 2-skeleton \(b_2\) | not asserted here | 111 | undefined until faces supplied |
| Source evidence for this structure | unavailable | unavailable | unavailable |

The table is a comparison of model predictions, not a claim that the source satisfies any column.

## 6. A fourth, null hypothesis H0 — cardinality only

For completeness, retain
\[
H_0:\quad |V|=64
\]
with no adjacency or incidence assumptions. H0 is the only hypothesis that does not add combinatorial structure beyond the presently available cardinality statement.

H0 is not a failure of modelling. It is the correct baseline against which every stronger hypothesis must be tested.

## 7. Discriminating evidence: what would decide between them?

The following source-side observations would have different discriminatory power:

1. **Only the aggregate count 64:** distinguishes none of H1, H2, H3.
2. **An exhaustive adjacency list:** tests H1 and H3 at graph level and can test graph isomorphism with the Q6 1-skeleton. It cannot determine square or cube incidences.
3. **An exhaustive square-boundary table:** distinguishes the H1 product cellulation from the H2 square structure, provided the edge and face identifiers are source-derived.
4. **An exhaustive 3-cell boundary table:** tests the proposed higher cellulation and the chain identity \(\partial_2\partial_3=0\).
5. **An explicit aggregate-to-EPRL-cell map with labels and orientations:** is needed for a spin-foam correspondence. Matching cardinalities is insufficient.

Every input must include a provenance statement and an exhaustiveness declaration. An omitted face table means “unknown”, not “zero faces”.

## 8. Proposed order of investigation

1. Keep H0 as the source baseline.
2. Use H3 as a graph-level test only if source adjacency is recovered.
3. Test H1 if the source gives evidence for three periodic four-state directions or an equivalent product action.
4. Test H2 only against independently recovered face and cell incidences, not by using Q6 to fill missing data.
5. Attempt EPRL correspondence only after a source-side 2-complex and an explicit map have been specified.

This order prevents circular confirmation: one must not assume Q6 to reconstruct incidences and then cite the reconstructed incidences as evidence for Q6.

## 9. Status ledger

| Statement | Status |
|---|---|
| \(64=4^3\) gives a natural abstract coordinate carrier | DERIVED / modelling convention |
| H1 has \((f_0,f_1,f_2,f_3)=(64,192,192,64)\) | EXACT consequence of H1 |
| H1 full-space Betti numbers are \((1,3,3,1)\) | EXACT consequence of H1 |
| H2 candidate has \((64,192,240,160)\) and 2-skeleton \(b_2=111\) | Existing Q6 candidate certificates |
| H3 forces 192 edges under 6-regularity | EXACT consequence of H3 |
| Original kernel-64 satisfies H1, H2, or H3 | OPEN |
| Original kernel-64 is isomorphic to Q6 | OPEN |
| Original aggregates correspond to EPRL 2-complex vertices | OPEN |

## 10. Decision

The three useful structural hypotheses are now explicit and distinguishable:

- H1 tests a periodic \(4\times4\times4\) interpretation.
- H2 tests the richer Q6 cellulation.
- H3 tests only a six-regular bipartite graph.
- H0 preserves the source-supported cardinality statement without over-interpretation.

No winner can be selected from the currently available source information. The next valid advance is to obtain source-side adjacency or incidence evidence, or to derive an independent physical principle that selects one of these extensions. Until then, all source-identification claims remain **OPEN**.
