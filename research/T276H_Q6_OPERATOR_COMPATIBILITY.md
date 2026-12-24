# T276-H — Exact operator-compatibility obstruction for the T276-G intertwiners

**Base:** T276-G / PR #1624.  
**Status:** exact negative certificate for the five sparse A4 intertwiners constructed in T276-G.  
**No claim:** this does not rule out a different A4 embedding into the Q6 cube automorphism group, a larger-support intertwiner, or a different C60 operator.

## 1. The key distinction

T276-G used the diagonal linear action
\[
h\cdot(u,v)=(hu,hv),\qquad h\in A_4<GL(3,2).
\]
This is a valid action on the 64-element set, but it is not an action by automorphisms of the six-dimensional Hamming cube. The cube graph has edges at Hamming distance one; a general element of GL(3,2) does not preserve that metric.

The exact audit finds a counterexample edge and counts the adjacency mismatches for the 12 elements of this A4.

## 2. The 12-state image support

The regular A4 orbit selected in T276-G has seed 10 and is
\[
O=\{10,15,19,22,25,28,34,39,49,52,59,62\}.
\]
It contains no internal Hamming edges. Therefore its directed edge boundary has size
\[
|\partial O|=12\cdot6=72.
\]
The complement involution \(c(q)=63-q\) sends it to the disjoint set
\[
c(O)=\{1,4,11,14,24,29,35,38,41,44,48,53\}.
\]

Every T276-G matrix \(M_i\) has image exactly \(\mathbb Q[O]\), with rank 12.

## 3. Laplacian obstruction — independent of the source operator

Let
\[
L_Q=6I-A_{Q_6}.
\]
For each column of \(M_i\), the corresponding basis vector is supported at one vertex of O. Since O is an independent set, its six Hamming neighbors all lie outside O. Thus
\[
L_QM_i
\]
has exactly 72 nonzero entries outside the row support O (six for each of the 12 columns).

For **any** source-side matrix \(B\in M_{60}(\mathbb Q)\), the product \(M_iB\) remains supported on O, because every column of \(M_i\) is. Consequently
\[
\boxed{L_QM_i\ne M_iB\quad\text{for every }B\in M_{60}(\mathbb Q).}
\]
This is stronger than failure for one guessed C60 Laplacian: no 60-by-60 source operator can make the current maps intertwine with the full Q6 Laplacian.

## 4. Complement obstruction — independent of source involution

For the Q6 complement permutation C_Q, the image of \(C_QM_i\) is supported on c(O), disjoint from O. But for every source-side matrix B, \(M_iB\) is supported on O. Hence
\[
\boxed{C_QM_i\ne M_iB\quad\text{for every }B\in M_{60}(\mathbb Q).}
\]
In particular, no choice of source-side antipodal permutation can make the current five maps commute with Q6 complement.

## 5. Consequence and next valid direction

The T276-G result remains a genuine A4 representation intertwiner. What fails is its compatibility with the *geometric Q6 cube structure*. We must not call these maps chain maps or Hodge intertwiners.

The next mathematically valid route is to search for:
1. an A4 embedding into the actual cube automorphism group \(B_6=C_2\wr S_6\), then a common module map for that action; or
2. a larger A4-stable Q6 support whose span is invariant under the desired operator algebra, then compute the corresponding Hom-space; or
3. an A4-equivariant map only for the linear/Fano module, keeping the cubical Hodge structure as a separate representation until an explicit compatibility map is found.

No geometric C60–Q6 map, C60 graph Laplacian, or physical interpretation is inferred here.

## 6. Reproduction

\`\`\`bash
PYTHONPATH=. python3 scripts/audits/t276h_q6_operator_compatibility.py
PYTHONPATH=. python3 -m unittest tests.test_t276h_q6_operator_compatibility -v
\`\`\`

Epistemic labels:
- **EXACT_CERTIFICATE:** orbit support, cut count, complement disjointness, cube-adjacency counterexample, and impossibility of Laplacian/complement intertwining for all five current maps.
- **OPEN:** alternative cube-automorphic A4 action, larger-support maps, Hodge/chain compatibility for any alternative construction.
