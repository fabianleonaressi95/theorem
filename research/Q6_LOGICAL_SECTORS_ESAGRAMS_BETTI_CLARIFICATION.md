# Q6 logical sectors: esagrams, hypercube homology, and the edge-CSS audit

**Status:** clarification and correction note (research record; no new physical-qubit claim).  
**Scope:** distinguish the previously studied Q6/esagram topological sectors from the particular 192-edge CSS construction used in the Q6-LATTICE specification.

## 1. Why the statement k=0 is narrower than it first appears

The calculation
\[
H_X=B_1,\qquad H_Z=B_2^T,\qquad
k=192-\operatorname{rank}B_1-\operatorname{rank}B_2=0
\]
concerns one specific CSS realization:

- qubits are placed on the **192 edges** of Q6;
- vertex and square incidence maps are used as the two check families;
- the chain identity \(B_1B_2=0\) guarantees CSS commutation.

It establishes that this particular edge-qubit code has no encoded logical qubits. It does **not** establish that the Q6/esagram construction has no topological sectors, no homological degrees of freedom, or no other possible logical encoding.

The correct wording is therefore:

> The raw edge-qubit CSS pair \((B_1,B_2^T)\) has \(k=0\). This is a result about that placement of qubits and those checks only; it is not a no-go theorem for logical sectors in the Q6/esagram/hypercube construction.

## 2. Q6 counts and Betti data

For the six-dimensional hypercube:
\[
|C_0|=64,\qquad |C_1|=192,\qquad |C_2|=240.
\]
For the filled 2-skeleton, with boundary maps
\[
C_2\xrightarrow{B_2}C_1\xrightarrow{B_1}C_0,
\qquad B_1B_2=0,
\]
the ranks are
\[
\operatorname{rank}B_1=63,\qquad
\operatorname{rank}B_2=129.
\]
Consequently,
\[
\beta_0=1,\qquad \beta_1=192-63-129=0,
\]
and, because the 2-skeleton has no 3-cell boundary map,
\[
\beta_2=\dim\ker B_2=240-129=111.
\]

The value \(\beta_2=111\) is a genuine homological sector of the **truncated 2-skeleton**. It must not be discarded merely because the edge-qubit CSS code has \(k=0\). Conversely, \(\beta_2=111\) must not be relabelled automatically as 111 protected physical qubits: the encoding depends on which cells carry qubits and which higher-dimensional boundaries supply stabilizers.

## 3. Where homological logical qubits arise

For a chain complex with qubits on 2-cells,
\[
C_3\xrightarrow{B_3}C_2\xrightarrow{B_2}C_1,
\qquad B_2B_3=0,
\]
the standard homological CSS construction uses the 2-cell space as the qubit space. With a consistent row/column convention one may take
\[
H_X=B_3^T,\qquad H_Z=B_2,
\]
so that
\[
H_XH_Z^T=B_3^TB_2^T=(B_2B_3)^T=0.
\]
Its encoded dimension is
\[
k=\dim C_2-\operatorname{rank}B_3-\operatorname{rank}B_2
=\dim H_2(C_\bullet).
\]

This is the relevant bridge between Betti numbers and logical qubits: **the logical sector is homology of the chosen chain complex at the degree where qubits live**, not an arbitrary Betti number copied into a code formula.

For the truncated Q6 2-skeleton, there is no \(C_3\) and hence no 3-cell stabilizer family. Its \(\beta_2=111\) identifies 111 independent 2-cycle classes in that truncated complex. A qubit realization based only on that truncation is asymmetric and does not by itself establish a useful protected quantum memory; distance and the missing stabilizer family must be addressed.

If the full 3-cells of the six-cube are restored, the 3-boundaries must be included. Since the full cube is contractible, its ordinary homology has \(H_2=0\): the 111 cycles of the 2-skeleton are then filled by 3-cells. Thus the truncated-complex sector and the full-cube code are different mathematical objects. Relative homology, puncturing, boundary conditions, or a different esagram-derived complex may retain nontrivial logical sectors, but each requires its own explicit chain maps and checks.

## 4. Esagrams and the previously identified logical sectors

The esagram/hypercube construction is the geometric source structure and must be treated as such. The Q6-LATTICE edge-CSS audit is only one possible encoding on that structure; it is not a replacement for earlier esagram-sector constructions.

For every previously claimed logical sector, the repository record should identify:

1. the precise cell complex or graph-derived chain complex (including whether it is the 2-skeleton, full cube, a quotient, a cover, or a relative complex);
2. the degree on which qubits or logical variables are placed;
3. the boundary and coboundary operators, with coefficient field;
4. the X- and Z-stabilizer/check spaces and their commutation identity;
5. representatives of logical operators and their equivalence classes modulo stabilizers;
6. the resulting \(k\), minimum distance (or an explicit statement that it is not yet established), and boundary-condition dependence.

Until these data are linked to the earlier esagram construction, this note preserves the distinction without inventing a one-to-one identification between every esagram degree of freedom and a protected qubit.


### 4.1 Recovered historical audit: what was and was not established

The 64 I Ching hexagrams are the 64 binary words of \(\{0,1\}^6\), hence the 64 vertices/computational-basis labels of Q6. This is the six-bit configuration space; it is **not**, by itself, a demonstration of 64 encoded logical qubits.

A separate complete-cube CSS audit used 240 face qubits and the two boundary-derived check families. Their ranks were 129 and 111, giving
\\[
k=240-129-111=0.
\\]
The invariant statement is the rank count; matrix transposes and the X/Z naming depend on the boundary-matrix convention, so they must be dimension-checked against the actual stored incidence matrices before being copied into code. This agrees with contractibility of the full six-cube. It is distinct from the 192-edge CSS pair and from the truncated 2-skeleton Betti calculation.

The earlier research direction for nonzero logical sectors was to change the topology or boundary data—periodic Q6 (torus-type identifications), relative boundary conditions/punctures, or a two-sheet/biverso-Möbius construction—and then recompute homology and logical operators. The historical material retrieved for this correction did **not** contain a verified list of logical representatives or a proven nonzero encoded-qubit count for those variants. Therefore these are identified construction routes, not results to be advertised as already proved.

A previously circulated Freudenthal triangulation claim with nonzero ordinary Betti numbers for the unmodified cube (including claims such as \(b_3=49\)) was rejected in the audit: the full cube is contractible. Do not reuse those numbers as logical-qubit evidence. For periodic \(T^6\), the ordinary Betti numbers are instead \(b_k=\binom{6}{k}\), including \(b_3=20\); the actual discrete code still needs its own incidence matrices and distance analysis.


## 5. Required correction to Q6-LATTICE

The sentence “Equivalently, \(\beta_1=0\)” in the edge-CSS section is valid only for the edge-qubit realization. It must not be read as a statement that all Q6 Betti sectors vanish. The document must carry the following companion statement:

- \(\beta_1=0\) for the filled Q6 2-skeleton;
- \(\beta_2=111\) for that same truncated 2-skeleton;
- the edge-qubit CSS code has \(k=0\);
- a 2-cell homological code has logical dimension determined by \(H_2\), including the 3-cell boundary map and the chosen boundary conditions;
- the earlier esagram logical-sector construction remains a separate object to be recovered and cross-referenced, not overwritten by the edge-CSS result.

## 6. Verification plan

- Reconstruct \(B_1,B_2\) over \(\mathbb F_2\), verify dimensions, \(B_1B_2=0\), and ranks 63 and 129.
- Recompute \((\beta_0,\beta_1,\beta_2)=(1,0,111)\) for the 2-skeleton.
- If the 3-cells are included, construct \(B_3\), verify \(B_2B_3=0\), and compute \(\operatorname{rank}B_3\) and the full-complex \(\beta_2\).
- Build and test the separate 2-cell CSS pair; do not infer its distance from Betti numbers alone.
- Recover the exact prior esagram logical-operator representatives and map them to the above chain-complex description before claiming equivalence.

**Epistemic boundary:** the rank/Betti arithmetic above is an exact finite-complex statement under the stated cell counts and boundary maps. A protected physical qubit interpretation requires a specified CSS realization, stabilizer set, logical representatives, and distance analysis. No continuum or physical-qubit claim follows from Betti numbers alone.
