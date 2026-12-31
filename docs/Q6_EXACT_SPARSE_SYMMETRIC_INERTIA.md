# Q6 exact sparse symmetric inertia: algorithm decision record

**Status:** research design; no Q6 endpoint inertia is certified by this document.  
**Parent work:** PR #2001, branch `audit/q6-ab-exact-inertia`.  
**Scope:** select and validate an exact-arithmetic backend before running it on the 1128/1120-dimensional directional blocks.

## 1. Why the current route is not accepted as the final method

The current Python block LDL implementation performs rational Schur-complement updates. It is an exact-arithmetic prototype, not a fraction-free algorithm. Exact reconstruction is necessary, but it does not prevent numerator/denominator swell during elimination. A minimum-degree ordering controls only the symbolic fill pattern; it does not by itself control coefficient growth or guarantee a suitable indefinite pivot sequence.

The earlier Wilkinson-style row-elimination prototype is not an admissible inertia certificate: row-only swaps are not symmetric congruences. Any accepted factorization must preserve the form
\[
PAP^T = L D L^T
\]
(or provide another independently proved inertia-preserving identity), with all permutations applied symmetrically.

## 2. What the literature actually supports

1. **Bareiss / fraction-free elimination.** Bareiss-type algorithms replace repeated rational divisions with exact divisions by previously generated pivots. The paper *Common Factors in Fraction-Free Matrix Decompositions* discusses fraction-free decompositions and the pivot/exact-division mechanism. Its positive-definite result without pivoting must not be extrapolated to arbitrary indefinite matrices with dynamic 1x1/2x2 pivots.  
   https://doi.org/10.1007/s11786-020-00495-9

2. **Symmetric indefinite pivoting.** General symmetric-indefinite factorizations use simultaneous row/column permutations and 1x1/2x2 diagonal blocks. The inertia is read from the block diagonal factor by Sylvester's law. Threshold pivoting in Bunch–Kaufman-type methods is designed for numerical stability; it is not, by itself, a fraction-free exact algorithm.  
   Higham, *Accuracy and Stability of Numerical Algorithms*, SIAM, chapter on symmetric indefinite systems: https://epubs.siam.org/doi/book/10.1137/1.9780898718027

3. **Inertia-revealing sparse factorization.** Druinsky, Carlebach and Toledo, *Wilkinson's Inertia-Revealing Factorization and Its Application to Sparse Matrices*, is relevant to sparse inertia computation and fill. Its numerical algorithm is a design reference, not an exact rational certificate.  
   https://doi.org/10.1002/nla.2130  
   https://arxiv.org/abs/1511.08547

4. **Exact integer inertia.** Fortune, *Exact Computations of the Inertia of Symmetric Integer Matrices* (2000), addresses exact inertia as a distinct computational problem. It is a relevant reference for certified sign counting, not evidence that the present sparse Q6 implementation is already solved.  
   https://doi.org/10.1145/335305.335374

## 3. Proposed backend: exact modular reconstruction with a congruence certificate

The implementation should separate the fast discovery phase from the proof artifact.

### Phase A — canonical integer input

- Verify exact symmetry over \(\mathbb Q\).
- Clear denominators with a **positive** common multiplier \(s\), producing \(B=sA\in\mathbb Z^{n\times n}\). Since \(s>0\), \(\operatorname{In}(B)=\operatorname{In}(A)\).
- Preserve the original sparse pattern and record the multiplier and input hash.

### Phase B — symbolic ordering and pivot structure

- Compute a fill-reducing symmetric ordering from the graph (AMD/minimum-degree or nested dissection).
- Do not treat this ordering as a numerical pivot guarantee.
- Pivot decisions must use simultaneous row/column permutations. Candidate 1x1 and 2x2 pivots must be nonsingular; singular pivots require a separately specified rank/nullity path.
- Record every pivot block and permutation in a replayable ledger.

### Phase C — fraction-free / modular arithmetic experiment

Implement two small-matrix kernels and compare them before selecting one:

**C1. Fraction-free symmetric elimination.** Derive and prove the update formulas for both 1x1 and 2x2 pivots, including the exact-divisibility invariant and the sign correction caused by any scaling of the Schur complement. Do not label a generalized 2x2 Bareiss update correct until divisibility and congruence are proved for arbitrary pivot sequences.

**C2. Modular exact reconstruction.** Use primes to compute integer/rational intermediate data and CRT reconstruction, with rational reconstruction bounds and a deterministic stopping criterion. A modular factorization alone does not determine the real inertia: the reconstructed object must be checked over the integers/rationals and tied to an inertia-preserving identity. Bad primes (rank/pivot-pattern changes) must be detected and excluded.

A kernel is accepted only if it emits a certificate whose verification uses exact integer/rational arithmetic and does not repeat the expensive factorization.

### Phase D — independent certificate verifier

For a block LDL certificate, verify exactly:
\[
PBP^T-LDL^T=0.
\]
Require \(L\) unit lower triangular and \(D\) block diagonal with nonsingular 1x1/2x2 blocks, except for explicitly isolated zero blocks in a rank-revealing factorization. Count signs of 1x1 blocks; for a symmetric 2x2 block \(\begin{psmallmatrix}a&b\\b&c\end{psmallmatrix}\), use its exact determinant and trace (or exact principal-minor test) to determine its inertia. Verify the permutation is a bijection.

If a modular algorithm returns a different certificate form, its verifier must prove the corresponding congruence identity and derive inertia from that identity.

## 4. Q6-specific reduction

The existing geometric split in PR #2001 is a useful independent reduction, subject to rechecking its hypotheses in code:

| Family | scalar channel | directional channel |
|---|---:|---:|
| A | 592 | 1128 |
| B | 592 | 1120 |

Before any large factorization:
1. verify the cross-channel blocks are identically zero over \(\mathbb Q\);
2. verify the claimed scalar-channel identity, rather than assuming it;
3. certify the common 592-dimensional scalar block once;
4. run the selected exact backend only on the directional blocks;
5. add the channel inertias and compare with the endpoint targets [7, 6, 6, 7].

The Hodge-sector dimension counts and the geometric channel split are independent structural checks; neither substitutes for the endpoint inertia computation.

## 5. Acceptance tests before Q6

The backend must pass all of these using exact arithmetic:

- rational and integer symmetric matrices with known inertia;
- zero diagonal with nonzero off-diagonal (forces a 2x2 pivot);
- nonsingular and singular matrices, including exact nullity;
- pivot-order changes and simultaneous row/column swaps;
- negative and positive common scalings (negative scaling must flip positive/negative counts);
- sparse matrices with fill-producing graphs;
- exact reconstruction/certificate verification;
- agreement with an independent exact reference implementation on many small matrices.

Only after these tests pass should the workflow attempt the full Q6 directional blocks. The workflow must have one explicit trigger and a realistic timeout; benchmark subblocks are performance measurements, not endpoint certificates.

## 6. Current epistemic status

- Existing geometric split: **CONDITIONAL** until its cross-block and scalar-identity assertions pass on the actual endpoint matrices.
- Existing rational LDL prototype: **EXACT arithmetic prototype**, not yet accepted as a scalable Q6 certificate.
- Fraction-free 1x1/2x2 sparse indefinite backend: **OPEN**.
- Modular/CRT certificate backend: **OPEN**.
- Four Q6 endpoint inertias [7, 6, 6, 7]: **OPEN**.

No endpoint claim is upgraded by this design record.
