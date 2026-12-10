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


## 11. Exact reconciliation theorem: the 48 squares and 96 cubes

The discrepancy between H1 and H2 has an exact combinatorial explanation. It is not a discrepancy in the 1-skeleton: it is a choice of which graph cycles are declared to be 2-cells, and which 3-cubes are declared to be 3-cells.

### 11.1 Explicit graph isomorphism

Write a Q6 vertex as a bit string
\[
x=(a_1,b_1,a_2,b_2,a_3,b_3)\in\{0,1\}^6.
\]
For each pair define the two-bit Gray map
\[
00\mapsto0,\quad 01\mapsto1,\quad 11\mapsto2,\quad 10\mapsto3.
\]
Let \(\gamma(a,b)\in\mathbb Z/4\mathbb Z\) be this map and set
\[
\Phi(x)=\bigl(\gamma(a_1,b_1),\gamma(a_2,b_2),\gamma(a_3,b_3)\bigr).
\]
Flipping either bit in a pair moves its Gray coordinate by one step around C4. Conversely, every C4 edge is obtained by flipping exactly one of the two bits. Therefore \(\Phi\) is a bijection preserving adjacency, and
\[
Q_6^{(1)}\cong C_4\square C_4\square C_4.
\]
This is an explicit graph isomorphism, not merely a match of graph statistics.

### 11.2 Why there are exactly 48 additional Q6 squares

The 2-faces of the six-cube are indexed by choosing two distinct bit directions and fixing the other four bits. There are
\[
\binom62 2^4=15\cdot16=240.
\]
Partition the six bit directions into the three Gray pairs
\(P_i=\{a_i,b_i\}\).

There are two disjoint types:

- **Within-pair faces:** choose both directions from one pair. There are \(3\) choices of pair and \(2^4=16\) assignments of the other bits, hence \(3\cdot16=48\) faces. Under \(\Phi\), their boundaries are the three families of coordinate C4 cycles. These are cycles in the graph, but are not 2-cells of the standard product cellulation of the 3-torus.
- **Cross-pair faces:** choose one bit direction from each of two distinct Gray pairs. There are \(\binom32\cdot2^2=12\) choices of direction pair and \(2^4=16\) assignments of fixed bits, hence \(12\cdot16=192\) faces. These are exactly the standard product squares of \(C_4^3\): one edge in each of two factors, with the third coordinate fixed.

Thus the 240 Q6 square faces split exactly as
\[
240=192+48.
\]
The extra 48 are identified explicitly: they are the three families of fundamental coordinate cycles, one family for each C4 factor and 16 choices of the other four bits.

### 11.3 Why there are exactly 96 additional Q6 cubes

A 3-face of the six-cube is indexed by choosing three bit directions and fixing the other three bits. Hence
\[
\binom63 2^3=20\cdot8=160.
\]
Classify the selected directions by their occupancy among the three Gray pairs:

- **One direction from each of the three pairs (type 1+1+1):** there are \(2^3=8\) direction choices and \(2^3=8\) assignments of fixed bits, giving \(8\cdot8=64\) cubes. These are exactly the 64 standard product 3-cells of the periodic cubulation.
- **Both directions from one pair and one direction from a second pair (type 2+1+0):** choose the full pair in 3 ways, the second pair in 2 ways, the selected bit in that pair in 2 ways, and the three fixed bits in \(2^3=8\) ways. This gives \(3\cdot2\cdot2\cdot8=96\) cubes.

There is no third occupancy type for a 3-element subset of three 2-element pairs. Therefore
\[
160=64+96.
\]
The 96 additional cubes are precisely those whose three varying bit directions occupy two Gray pairs with pattern 2+1.

### 11.4 Theorem and consequence

**Theorem.** Under the explicit Gray bijection \(\Phi\), the Q6 hypercube graph and the periodic product graph have the same 1-skeleton. The standard product cubulation selects 192 of the 240 Q6 square cycles and 64 of the 160 Q6 3-cubes. The omitted cells are exactly 48 within-pair square faces and 96 type-2+1 cube faces.

**Proof.** The graph statement follows because each bit flip changes exactly one Gray coordinate by one C4 edge. The square and cube counts follow from the disjoint direction-occupancy partitions above. The descriptions of the selected product cells follow from the product-cell rule: a product k-cell varies in k distinct C4 factors, hence uses at most one bit direction from each Gray pair. Conversely, every such selection is a product cell. QED.

**Important boundary of the result.** This theorem resolves the H1/H2 counting discrepancy at the level of the two explicitly defined candidate complexes. It does not show that the source kernel-64 aggregates carry either cellulation. In particular, it does not manufacture source incidences, and it does not close the kernel-64-to-Q6 identification. That source question remains **OPEN** until independent aggregate incidence data are supplied.


## 12. A no-go theorem from the actual source premises

The published kernel-64 premise is a three-dimensional scale statement: the aggregation scale is four times the PSU scale, so the volume ratio is (4^3=64). The source also discusses a surface-information ratio. Neither statement assigns labels to the 64 volume elements, specifies which elements touch, or declares any graph cycle to be a 2-cell. In particular, the physical (4^3) scaling is not a six-bit degree-of-freedom postulate.

This gives a rigorous logical obstruction to deriving Q6 from the published premises alone.

### Proposition (incidence underdetermination)

Let (P) consist only of:
1. a set (V) of 64 aggregate placeholders, motivated by a three-dimensional volume ratio (4^3);
2. any scalar volume/surface information ratios that depend only on the aggregate scale and not on pairwise or higher incidence labels.

Then (P) does not determine the 1-skeleton, the square 2-cells, the 3-cells, or the second Betti number of a proposed 2-skeleton.

**Proof.** The premises are invariant under every permutation of the 64 placeholders and contain no binary relation on pairs, no selected 4-cycles, and no selected 3-cell boundaries. Consequently they cannot distinguish two structures on the same carrier that have the same aggregate scale but different incidence data. Explicit examples are H1 and H2: both have 64 vertices and 192 edges, and their 1-skeleta are isomorphic by the Gray map of §11, yet their declared square sets differ (192 versus 240). Their 2-skeleton second Betti numbers are different, as computed below (66 versus 111). Thus (P) cannot entail (b_2=111). QED.

### Exact computation for H1: the periodic product 2-skeleton

For one factor (C_4), the cellular chain complex has four vertices and four oriented edges, with boundary (e_imapsto v_{i+1}-v_i) (indices modulo four). Its boundary map has rank 3 and its homology has rank 1 in degrees 0 and 1. The product chain complex for (T^3=C_4^3) has
[
(operatorname{rank}C_0,operatorname{rank}C_1,operatorname{rank}C_2,operatorname{rank}C_3)
=(64,192,192,64).
]
The tensor-product boundary maps have exact ranks
[
(operatorname{rank}partial_1,operatorname{rank}partial_2,operatorname{rank}partial_3)
=(63,126,63).
]
Hence the 2-skeleton, before attaching 3-cells, has
[
b_0=1,qquad b_1=192-63-126=3,
]
[
oxed{b_2=192-126=66}.
]
After the 64 product 3-cells are attached, (operatorname{rank}partial_3=63), and the full torus has (b_2=192-126-63=3), as expected.

For H2/Q6, the certified 2-skeleton has (f=(64,192,240)), (b_0=1), (b_1=0), and therefore
[
oxed{b_2=240-(192-64+1)=240-129=111}.
]
This comparison is exact. The same 1-skeleton supports different 2-cell selections and therefore different (b_2).

### Consequence for the research question

The statement “kernel-64 has 64 aggregates” plus the three-dimensional scale ratio does not prove (b_2=111). To prove that value for the physical kernel, one must add an independent physical/geometric rule that selects the 240 square boundaries (and, if a 3-complex is claimed, the 160 3-cell boundaries). A six-bit Q6 encoding cannot serve as that rule unless independently derived from the source physics.

**Status:** the non-implication (P\not\Rightarrow b_2=111) is **PROVED** by the two explicit candidate models. The source-specific value of (b_2) remains **OPEN**, not because the arithmetic is unfinished, but because the source premises do not define the chain complex whose homology is being asked for.


## 13. Relative-homology proof of \(b_2(Q6^{(2)})=111\)

The 48 additional Q6 squares have a precise homological role. They are not 48 independent new homology generators: they attach along 48 parallel representatives of the three fundamental coordinate loops of the periodic product torus.

Let \(X=(C_4^3)^{(2)}\) be the standard product 2-skeleton, and let \(Y\) be obtained by attaching the 48 within-Gray-pair Q6 squares. By §11, \(Y=Q6^{(2)}\) as a 2-dimensional CW complex under the Gray vertex bijection.

### Lemma: the attaching map has rank three

The 48 attaching loops split into three families of 16. The family for coordinate \(i\) consists of the coordinate \(C_4\)-loops with the other two coordinates fixed. In \(H_1(X;\mathbb Z)\cong\mathbb Z^3\), all 16 loops in family \(i\) represent the same generator \(e_i\), up to orientation sign. Parallel coordinate loops are homologous because product squares in \(X\) give cylinders between them.

Therefore the relative boundary homomorphism
\[
\delta:H_2(Y,X;\mathbb Z)\cong\mathbb Z^{48}
\longrightarrow H_1(X;\mathbb Z)\cong\mathbb Z^3
\]
has columns (equivalently, after transposition, rows) equal to signed copies of \(e_1,e_2,e_3\), with 16 copies of each. Hence
\[
\operatorname{rank}\delta=3,\qquad
\operatorname{rank}\ker\delta=48-3=45,
\qquad
\operatorname{coker}\delta=0.
\]

### Theorem

The product 2-skeleton has
\[
H_1(X;\mathbb Z)\cong\mathbb Z^3,\qquad
H_2(X;\mathbb Z)\cong\mathbb Z^{66}
\]
by §12. The long exact sequence of the pair \((Y,X)\) contains
\[
0\longrightarrow H_2(X)
\longrightarrow H_2(Y)
\longrightarrow \mathbb Z^{48}
\xrightarrow{\delta}\mathbb Z^3
\longrightarrow H_1(Y)
\longrightarrow0.
\]
Since \(\delta\) is surjective, \(H_1(Y)=0\), and the sequence gives
\[
0\longrightarrow\mathbb Z^{66}
\longrightarrow H_2(Y)
\longrightarrow\mathbb Z^{45}
\longrightarrow0.
\]
All groups are free abelian, so
\[
H_2(Y)\cong\mathbb Z^{111}.
\]
Consequently,
\[
\boxed{b_0(Q6^{(2)})=1,\quad b_1(Q6^{(2)})=0,\quad b_2(Q6^{(2)})=66+45=111.}
\]

This proves the Q6 2-skeleton Betti number by an explicit topological construction, not merely by Euler characteristic. The 48 extra faces kill the three torus \(H_1\) generators; their 45 independent relations among themselves contribute 45 new \(H_2\) classes.

**Scope.** This is an exact theorem about the Q6 candidate 2-skeleton. It does not infer that the physical kernel-64 source selects these 48 loops as 2-cells. That source-identification question remains OPEN. The theorem does, however, identify exactly what additional geometric rule a physical derivation must reproduce.


## 15. Candidate selection law: elementary-commutator plaquette flatness

The previous sections establish that the 48 additional Q6 faces are the three within-Gray-pair families of coordinate C4 loops. This section identifies a compact local axiom that selects them, and states exactly what is and is not supplied by the kernel-64 source.

### 15.1 Algebraic refinement hypothesis

Assume, as an additional hypothesis, that the 64 aggregate states form a torsor for
\[
G=(\mathbb Z/2\mathbb Z)^6
\]
with six elementary involutions \(s_1,\ldots,s_6\) acting freely and transitively. Group the generators into three distinguished pairs
\[
P_1=\{s_1,s_2\},\quad P_2=\{s_3,s_4\},\quad P_3=\{s_5,s_6\},
\]
where each pair resolves one four-state coordinate.

### 15.2 Local law: flat elementary commutators

For every pair of distinct elementary transformations \(s_i,s_j\), impose the plaquette closure rule:

- the two-step paths \(s_i s_j\) and \(s_j s_i\) have the same endpoint (zero commutator holonomy);
- the resulting four-edge orbit is filled by an elementary 2-cell.

The first clause is algebraic commutativity. The second is the geometric flatness/face-selection axiom: a graph 4-cycle is not automatically a 2-cell unless this rule declares it filled. This distinction is essential.

### 15.3 Exact count theorem

For a fixed pair \(i<j\), fixing the other four binary coordinates gives one orbit of the subgroup \(\langle s_i,s_j\rangle\), hence one square. There are \(2^4=16\) choices of the fixed coordinates. Therefore every generator pair contributes exactly 16 plaquettes. Since there are \(\binom62=15\) pairs,
\[
f_2=15\cdot16=240.
\]

The three pairs internal to \(P_1,P_2,P_3\) contribute
\[
3\cdot16=48
\]
within-pair faces. The remaining \(\binom32\cdot 2^2=12\) cross-pair direction pairs contribute
\[
12\cdot16=192
\]
product faces. Thus the rule selects precisely the missing 48 faces:
\[
240=192+48.
\]
Under the Gray pairing, these are exactly the coordinate C4 loops whose attachments were used in §13. The already-proved relative-homology theorem then yields
\[
b_1=0,\qquad b_2=111.
\]

### 15.4 Physical interpretation and falsifiability

A possible physical reading is that each four-state spatial coordinate has two independent binary elementary transitions, and that elementary transport is locally path-independent: exchanging the order of two transitions produces no residual holonomy. Requiring every such elementary commutator loop to be a filled plaquette is the discrete analogue of a zero-curvature/flatness constraint.

This is a candidate selection principle, not yet a deduction from the published kernel-64 construction. The source supports the scale change and the count 64, but does not state a free transitive \((\mathbb Z_2)^6\) action, identify six elementary involutions, or impose plaquette flatness. The scale ratio \(4^3\) alone does not imply these data. In particular, the refinement into six binary generators is an extra structural postulate, not a consequence of three spatial directions without further physical input.

The hypothesis is falsifiable: a source-derived transition table must exhibit six involutions acting freely and transitively on the 64 states; measured/computed commutator holonomies must be trivial for all generator pairs; and the physical face rule must fill the corresponding 240 orbits. A nontrivial commutator, missing orbit, or source face list inconsistent with these orbits rejects this selection law.

### 15.5 Status

| Claim | Status |
|---|---|
| Six commuting involutions acting freely and transitively imply 240 pair-orbit squares under the stated filling rule | **PROVED** |
| The 48 within-pair squares are exactly the three internal-generator families | **PROVED** |
| The 48-face attachment pattern gives Q6 2-skeleton \(b_2=111\) | **PROVED** in §13 |
| Kernel-64 source supplies the six involutions and their transition table | **OPEN** |
| Kernel-64 source imposes zero commutator holonomy and fills all such plaquettes | **OPEN** |
| Physical kernel-64 therefore has \(b_2=111\) | **OPEN** |

The new exact verifier enumerates all 240 generator-pair orbits and checks the two orders of the elementary flips agree, with the split 48+192. It certifies the finite combinatorics of the proposed law; it does not turn the source-side postulates into observed facts.
## 14. Explicit chain certificate for all 48 attaching loops

Section 13 identifies the 48 added faces with three families of coordinate loops. The finite verifier now checks this statement at chain level, rather than representing the attachment map only by a pre-filled rank-three matrix.

For each axis (i\in\{0,1,2\}) and each pair of fixed values of the other two coordinates, let (L_{i;p,q}\in C_1(X;\mathbb Z)) be the positively oriented four-edge coordinate loop. The verifier constructs all (3\cdot4\cdot4=48) such chains and checks:

1. (\partial_1 L_{i;p,q}=0) for every loop;
2. (L_{i;p,q}-L_{i;0,0}=\partial_2 S_{i;p,q}), where (S_{i;p,q}) is an explicitly assembled sum of product squares forming a cylinder between the parallel loops;
3. the 48 loops therefore map in (H_1(X;\mathbb Z)\) to 16 copies of each coordinate generator, up to orientation.

This establishes the attachment-map matrix from actual cellular chains: its image is generated by (e_1,e_2,e_3), so its rank is exactly three. Together with the already checked product boundary matrices, the relative-homology computation gives (b_2=66+(48-3)=111).

**Status:** EXACT_CERTIFICATE for the finite chain identities and PROVED for the relative-homology conclusion. The physical kernel-64 source still has no supplied face-incidence table; its identification with this attachment pattern remains OPEN.
