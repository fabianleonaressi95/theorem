# T356 — lower bounds for block-local split-Hodge metrics

## Question

T354 supplies a non-diagonal positive Gram matrix \(G_k\) satisfying
\(G_kP_k=R_k^{\mathsf T}\). T355 proves that a positive diagonal Gram
matrix cannot satisfy this identity for the fixed quotient pullback
\(P_k\) and section retraction \(R_k\).

T356 asks how large the blocks must be if \(G_k\) is allowed to be
positive definite and block diagonal with respect to a partition of
the source-cell basis.

## Exact block-fibre lemma

Let \(B\) be one block of the partition. The block equation is
\[
G_B(P_k)_B=(R_k^{\mathsf T})_B.
\]
Because \(G_B\) is positive definite, it is invertible, and therefore
\[
\operatorname{rank}(P_k)_B
=\operatorname{rank}(R_k^{\mathsf T})_B.
\]
Every nonzero row of \(P_k\) is a signed coordinate vector: it records
the unique target cell to which that source cell maps. Hence the rank
on the left is exactly the number of distinct target cells represented
among the nondegenerate source cells in \(B\).

The matrix \(R_k^{\mathsf T}\) has one nonzero row for each target cell,
at its chosen section lift, and zero rows at all other source cells.
Its rank on the block is therefore the number of section lifts lying
in \(B\). Equality of ranks forces the section lift of every target
cell represented in \(B\) to lie in \(B\).

Now take any source lift \(\sigma\) of a target cell \(\tau\). Its block
must contain the section lift of \(\tau\). Since that section lift lies
in exactly one block of a partition, every lift of \(\tau\) must lie in
that same block. Thus **each quotient fibre is indivisible by any
block partition compatible with the positive split-adjoint equation**.

## Exact Q6 to Q3 lower bounds

The quotient has the following nondegenerate cell-fibre sizes:

| Cochain degree | Target cells | Source lifts per target cell | Necessary block size |
|---:|---:|---:|---:|
| 0 (vertices) | 8 | 8 | at least 8 |
| 1 (edges) | 12 | 16 | at least 16 |
| 2 (squares) | 6 | 32 | at least 32 |

The values are obtained directly from the signed pullback matrix \(P_k\).
Degenerate source squares map to zero and do not weaken the lower bound.

## A geometric locality obstruction already in degree zero

For a fixed quotient vertex \(q\), its fibre is
\[
\Delta^{-1}(q)=\{(x,y)\in\mathbb F_2^3\times\mathbb F_2^3:x+y=q\}
=\{(q+y,y):y\in\mathbb F_2^3\}.
\]
For two distinct fibre elements indexed by \(y,y'\), their Q6 Hamming
distance is
\[
d_H((q+y,y),(q+y',y'))=2\,\mathrm{wt}(y+y').
\]
Thus the minimum pairwise distance is 2 and the maximum is 6. In
particular, no two distinct vertices in the same fibre are adjacent,
and any block containing the entire fibre has Q6 graph diameter at
least 6.

So the fixed split-Hodge adjoint cannot be realized by radius-one
vertex blocks; even before examining higher cochain degrees, the
required coupling spans the full diameter of a quotient fibre.

## Epistemic status and scope

- **PROVED:** every block in a positive block-diagonal solution must
  contain complete quotient fibres for the fixed \((P_k,R_k)\).
- **EXACT_CERTIFICATE:** fibre cardinalities are 8, 16, and 32 in
  degrees 0, 1, and 2; degree-zero fibre distances are exactly 2 to 6.
- **NOT CLAIMED:** a universal impossibility theorem for all local
  metrics. Different transfer/retraction maps, auxiliary stalks, or
  different notions of locality remain open.
- **NEXT QUESTION:** can a modified cellular transfer with auxiliary
  fibre variables achieve a genuinely radius-one local Hodge model?

## Reproduction

Run:
python -m unittest discover -s research/fano_heptagonal_bipyramid -v
python research/fano_heptagonal_bipyramid/q6_block_locality_lower_bound.py
